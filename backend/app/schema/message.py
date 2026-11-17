from pydantic import BaseModel
from typing import Literal


class MessageCreate(BaseModel):
    chat_id: str
    role: Literal["user", "assistant"]
    content: str