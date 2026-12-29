from datetime import datetime, timezone

from pydantic import BaseModel, ConfigDict, Field
from sqlalchemy import Boolean, Column, DateTime, ForeignKey, Integer, String, Text
from sqlalchemy.orm import declarative_base

Base = declarative_base()


def now():
    return datetime.now(timezone.utc)


class Chat(Base):
    __tablename__ = "chats"

    id = Column(Integer, primary_key=True)
    name = Column(String, nullable=False)
    sandbox_id = Column(String)
    plan = Column(Text)
    design = Column(Text)
    created_at = Column(DateTime(timezone=True), default=now)
    deleted_at = Column(DateTime(timezone=True))


class Message(Base):
    __tablename__ = "messages"

    id = Column(Integer, primary_key=True)
    channel_id = Column(Integer, ForeignKey("chats.id"), index=True, nullable=False)
    message = Column(Text, nullable=False)
    is_system = Column(Boolean, default=False)
    # User messages: pending -> in_progress -> completed or failed. Replies: completed.
    status = Column(String, index=True, nullable=False, default="pending")
    created_at = Column(DateTime(timezone=True), default=now)


class ChatCreate(BaseModel):
    name: str = Field(min_length=1, max_length=200)


class ChatResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    name: str
    created_at: datetime


class MessageCreate(BaseModel):
    channel_id: int
    message: str = Field(min_length=1, max_length=20_000)


class MessageResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    channel_id: int
    message: str
    is_system: bool
    status: str
    created_at: datetime
