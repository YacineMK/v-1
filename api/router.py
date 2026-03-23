from fastapi import APIRouter, HTTPException
from api.models.models import Chat, Message, ChatCreate, ChatResponse, MessageCreate, MessageResponse
from infra.cache.redis import get_redis
import logging
import json
from src.agents.orchestrator import agent as orchestrator
from src.schema.orchestrator_schema import OrchestratorOutput

logger = logging.getLogger("uvicorn.error")

router = APIRouter(prefix="/v1")

# ----------------- Channels (Chat) CRUD -----------------

@router.post("/channels", response_model=ChatResponse)
async def create_channel(request: ChatCreate):
    try:
        chat = await Chat.create(name=request.name)
        return ChatResponse(id=chat.id, name=chat.name)
    except Exception as e:
        logger.exception("Failed to create channel")
        raise HTTPException(status_code=500, detail=str(e))


@router.get("/channels", response_model=list[ChatResponse])
async def list_channels():
    chats = await Chat.filter(deleted_at__isnull=True).all()
    return [ChatResponse(id=c.id, name=c.name) for c in chats]


@router.delete("/channels/{channel_id}")
async def delete_channel(channel_id: int):
    chat = await Chat.get_or_none(id=channel_id)
    if not chat:
        raise HTTPException(status_code=404, detail="Channel not found")
    # Soft delete
    from datetime import datetime
    chat.deleted_at = datetime.utcnow()
    await chat.save()
    return {"message": "Channel deleted"}


# ----------------- Message Sending -----------------

@router.post("/messages", response_model=MessageResponse)
async def send_message(request: MessageCreate):
    try:
        # 1. Verify channel exists
        chat = await Chat.get_or_none(id=request.channel_id, deleted_at__isnull=True)
        if not chat:
            raise HTTPException(status_code=404, detail="Channel not found")

        # 2. Save User Message
        user_msg = await Message.create(
            channel=chat,
            message=request.message,
            is_system=False
        )

        try:
            redis_bus = get_redis()
        except RuntimeError:
            redis_bus = None
            logger.error("Redis not connected")

        # 3. Process with Orchestrator (Structured Output)
        try:
            response = orchestrator.run(
                request.message,
                response_model=OrchestratorOutput
            )
            
            if isinstance(response.content, str):
                try:
                    # Strip markdown blocks if the agent returned them
                    clean_content = response.content.replace("```json", "").replace("```", "").strip()
                    output_data = json.loads(clean_content)
                except Exception:
                    output_data = {"status": "need_info", "questions": [{"id": "fallback", "question": response.content, "type": "select", "options": ["Understood"]}]}

            else:
                try:
                    output_data = response.content.model_dump()
                except AttributeError:
                    output_data = response.content.dict() if hasattr(response.content, "dict") else dict(response.content)

            system_text = json.dumps(output_data)
            
            # Save System Response
            sys_msg = await Message.create(
                channel=chat,
                message=system_text,
                is_system=True
            )

            # If it's a "need_info" status with questions, send directly back to user
            if output_data.get("status") == "need_info":
                return MessageResponse(
                    id=sys_msg.id,
                    channel_id=chat.id,
                    message=sys_msg.message,
                    is_system=True
                )
            
            # If it's "ready", schedule to Redis and return the response back
            elif output_data.get("status") == "ready":
                if redis_bus:
                    redis_bus.publish("task_channel", {
                        "channel_id": chat.id,
                        "mode": output_data.get("mode"),
                        "data": output_data
                    })
                return MessageResponse(
                    id=sys_msg.id,
                    channel_id=chat.id,
                    message=sys_msg.message,
                    is_system=True
                )
            
            else:
                return MessageResponse(
                    id=sys_msg.id,
                    channel_id=chat.id,
                    message=sys_msg.message,
                    is_system=True
                )

        except Exception as oe:
            logger.exception("Orchestrator failed")
            # Save error as system message
            sys_msg = await Message.create(
                channel=chat,
                message=json.dumps({"error": str(oe)}),
                is_system=True
            )
            return MessageResponse(
                id=sys_msg.id,
                channel_id=chat.id,
                message=sys_msg.message,
                is_system=True
            )

    except HTTPException:
        raise
    except Exception as e:
        logger.exception("Message processing failed")
        raise HTTPException(status_code=500, detail=str(e))


@router.get("/test")
async def test_endpoint():
    return {"message": "Hello, World!"}
