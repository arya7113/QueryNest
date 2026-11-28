from pydantic import BaseModel, Field
from typing import Literal


class MessageCreate(BaseModel):
    chat_id: str 
    role: Literal["user", "assistant"]
    content: str = Field(min_length=1, max_length=10000)

class FirstMessageCreate(BaseModel):
    content: str = Field(min_length=1, max_length=10000)
