from pydantic import BaseModel, ConfigDict
from datetime import datetime
from typing import Any, Optional


class LoginRequest(BaseModel):
    email: str
    password: str
    remember_me: bool = False



class UserSchema(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    username: str
    email: str
    is_active: bool
    created_at: datetime
    updated_at: datetime


class UserRequest(BaseModel):
    username: str
    email: str


class UserResponse(BaseModel):
    message: str
    model: Optional[UserSchema] = None


class MessageHistorySchema(BaseModel):
    id: int
    thread_id: str
    message: Any
    created_at: datetime


class InfoResponse(BaseModel):
    message: str
    status: str = "success"
