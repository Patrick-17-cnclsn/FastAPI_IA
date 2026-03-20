from pydantic import BaseModel
from datetime import datetime

class MessageRequest(BaseModel):
    message: str

class MessageResponse(BaseModel):
    id: int
    user_msg: str
    bot_reply: str
    created_at: datetime

    class Config:
        from_attributes = True

