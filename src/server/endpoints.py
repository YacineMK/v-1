from datetime import datetime, timezone

from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy import select
from sqlalchemy.orm import Session

from infra.db.models import Chat, ChatCreate, ChatResponse, Message, MessageCreate, MessageResponse
from infra.db.postgres import get_db

router = APIRouter(prefix="/v1")


def get_chat(channel_id: int, db: Session = Depends(get_db)) -> Chat:
    chat = db.get(Chat, channel_id)
    if chat is None or chat.deleted_at:
        raise HTTPException(status_code=404, detail="Channel not found")
    return chat


@router.post("/channels", response_model=ChatResponse)
def create_channel(request: ChatCreate, db: Session = Depends(get_db)):
    chat = Chat(name=request.name)
    db.add(chat)
    db.commit()
    return chat


@router.get("/channels", response_model=list[ChatResponse])
def list_channels(db: Session = Depends(get_db)):
    return db.scalars(select(Chat).where(Chat.deleted_at.is_(None)).order_by(Chat.id)).all()


@router.get("/channels/{channel_id}", response_model=ChatResponse)
def get_channel(chat: Chat = Depends(get_chat)):
    return chat


@router.delete("/channels/{channel_id}")
def delete_channel(chat: Chat = Depends(get_chat), db: Session = Depends(get_db)):
    chat.deleted_at = datetime.now(timezone.utc)
    db.commit()
    return {"message": "Channel deleted"}


@router.post("/messages", response_model=MessageResponse)
def send_message(request: MessageCreate, db: Session = Depends(get_db)):
    """Save the message. The worker picks it up and answers in the same channel."""
    get_chat(request.channel_id, db)
    message = Message(channel_id=request.channel_id, message=request.message)
    db.add(message)
    db.commit()
    return message
