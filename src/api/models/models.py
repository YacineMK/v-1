from tortoise.models import Model
from tortoise import fields
from pydantic import BaseModel
from typing import Optional


class Chat(Model):
    id = fields.IntField(pk=True)
    name = fields.CharField(max_length=255)
    created_at = fields.DatetimeField(auto_now_add=True)
    deleted_at = fields.DatetimeField(null=True)

    class Meta:
        table = "chats"


class Message(Model):
    id = fields.IntField(pk=True)
    channel = fields.ForeignKeyField("models.Chat", related_name="messages", on_delete=fields.CASCADE)
    message = fields.TextField()
    is_system = fields.BooleanField(default=False)
    created_at = fields.DatetimeField(auto_now_add=True)

    class Meta:
        table = "messages"
        indexes = [("channel_id",)]


class ChatCreate(BaseModel):
    name: str

class ChatResponse(BaseModel):
    id: int
    name: str

class MessageCreate(BaseModel):
    channel_id: int
    message: str

class MessageResponse(BaseModel):
    id: int
    channel_id: int
    message: str
    is_system: bool
