from pydantic import BaseModel, Field


class MessageCreate(BaseModel):
    chat_id: str 
    content: str = Field(min_length=1, max_length=10000)

class FirstMessageCreate(BaseModel):
    content: str = Field(min_length=1, max_length=10000)
