from sqlalchemy import Column, Integer, String, DateTime, Text, Boolean
from sqlalchemy.ext.declarative import declarative_base
from datetime import datetime
from pydantic import BaseModel

Base = declarative_base()


class Chat(Base):
    __tablename__ = "chats"
    
    id = Column(Integer, primary_key=True, index=True)
    name = Column(String, index=True)
    created_at = Column(DateTime, default=datetime.utcnow)
    deleted_at = Column(DateTime, nullable=True)


class Message(Base):
    __tablename__ = "messages"
    
    id = Column(Integer, primary_key=True, index=True)
    channel_id = Column(Integer, index=True)
    message = Column(Text)
    is_system = Column(Boolean, default=False)
    created_at = Column(DateTime, default=datetime.utcnow)


class ChatCreate(BaseModel):
    name: str


class ChatResponse(BaseModel):
    id: int
    name: str
    created_at: datetime


class MessageCreate(BaseModel):
    channel_id: int
    message: str
    is_system: bool = False


class MessageResponse(BaseModel):
    id: int
    channel_id: int
    message: str
    is_system: bool
    created_at: datetime
