from fastapi import APIRouter, Depends
from app.services.message_service import create_message, get_messages, generate_reply
from app.core.security import get_current_user
from app.schema.message import MessageCreate



router = APIRouter(prefix="/messages", tags=["messages"])

@router.post("")
def create_new_message(data: MessageCreate, user=Depends(get_current_user)):
    user_message = create_message(data.chat_id, user["user_id"], data.content)
    assistant_message = generate_reply(data.chat_id, user["user_id"])
    return {
        "user_message": user_message,
        "assistant_message": assistant_message
    }
    
@router.get("/{chat_id}")
def fetch_messages(chat_id: str, limit: int = 20, user=Depends(get_current_user)):
    return get_messages(chat_id, user["user_id"], limit)

