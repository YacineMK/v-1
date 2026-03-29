from fastapi import APIRouter, HTTPException, Depends
from sqlalchemy.orm import Session
from infra.db.postgres import get_db
from infra.db.models.models import Chat, Message, ChatCreate, ChatResponse, MessageCreate, MessageResponse
from infra.cache.redis import redis_bus
from agents.orchestrator import agent as orchestrator_agent
import logging
from datetime import datetime
import json

logger = logging.getLogger("uvicorn.error")

router = APIRouter(prefix="/v1")


@router.post("/channels", response_model=ChatResponse)
async def create_channel(request: ChatCreate, db: Session = Depends(get_db)):
    chat = Chat(name=request.name)
    db.add(chat)
    db.commit()
    db.refresh(chat)
    return ChatResponse(id=chat.id, name=chat.name, created_at=chat.created_at)


@router.get("/channels", response_model=list[ChatResponse])
async def list_channels(db: Session = Depends(get_db)):
    chats = db.query(Chat).filter(Chat.deleted_at == None).all()
    return [ChatResponse(id=c.id, name=c.name, created_at=c.created_at) for c in chats]


@router.delete("/channels/{channel_id}")
async def delete_channel(channel_id: int, db: Session = Depends(get_db)):
    chat = db.query(Chat).filter(Chat.id == channel_id).first()
    if not chat:
        raise HTTPException(status_code=404, detail="Channel not found")
    chat.deleted_at = datetime.utcnow()
    db.commit()
    return {"message": "Channel deleted"}


@router.post("/messages", response_model=MessageResponse)
async def send_message(request: MessageCreate, db: Session = Depends(get_db)):
    chat = db.query(Chat).filter(Chat.id == request.channel_id, Chat.deleted_at == None).first()
    if not chat:
        raise HTTPException(status_code=404, detail="Channel not found")

    msg = Message(
        channel_id=request.channel_id,
        message=request.message,
        is_system=request.is_system
    )
    db.add(msg)
    db.commit()
    db.refresh(msg)

    try:
        logger.info(f"[ORCHESTRATOR] Processing: {request.message[:50]}...")
        response = orchestrator_agent.run(request.message)
        
        orchestrator_content = response.content
        try:
            orchestrator_json = json.loads(orchestrator_content.replace('```json\n', '').replace('\n```', '').strip())
        except (json.JSONDecodeError, AttributeError):
            orchestrator_json = orchestrator_content
        
        task_data = {
            "channel_id": request.channel_id,
            "data": orchestrator_json
        }
        redis_bus.publish("task_channel", task_data)
        logger.info(f"[QUEUE] Task queued for channel {request.channel_id}")
    except Exception as e:
        logger.error(f"[ERROR] Orchestrator failed: {e}")

    return MessageResponse(
        id=msg.id,
        channel_id=msg.channel_id,
        message=msg.message,
        is_system=msg.is_system,
        created_at=msg.created_at
    )


@router.get("/messages/{channel_id}", response_model=list[MessageResponse])
async def get_messages(channel_id: int, db: Session = Depends(get_db)):
    messages = db.query(Message).filter(Message.channel_id == channel_id).all()
    return [
        MessageResponse(
            id=m.id,
            channel_id=m.channel_id,
            message=m.message,
            is_system=m.is_system,
            created_at=m.created_at
        )
        for m in messages
    ]
