from fastapi import APIRouter, Depends
from app.services.chat_service import create_chat, create_chat_with_first_message, get_user_chats, delete_chat
from app.services.message_service import generate_reply
from app.core.security import get_current_user
from app.schema.message import FirstMessageCreate


router = APIRouter(prefix="/chats", tags=["chats"])

@router.post("")
def create_new_chat(user=Depends(get_current_user)):

    return create_chat(user["user_id"])

@router.post("/first-message")
def create_chat_with_message(data: FirstMessageCreate, user=Depends(get_current_user)):
    result = create_chat_with_first_message(user["user_id"], data.content)
    assistant_message = generate_reply(result["chat"]["id"], user["user_id"])
    
    return {
        "chat": result["chat"],
        "user_message": result["message"],
        "assistant_message": assistant_message
    }

@router.get("")
def fetch_chats(user=Depends(get_current_user)):
    return get_user_chats(user["user_id"])

@router.delete("/{chat_id}")
def delete_a_chat(chat_id: str, user=Depends(get_current_user)):
    return delete_chat(chat_id, user["user_id"])
