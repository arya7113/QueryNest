from fastapi import APIRouter, Depends
from app.services.chat_service import create_chat, get_user_chats
from app.core.security import get_current_user

router = APIRouter(prefix="/chats", tags=["chats"])

@router.post("")
def create_new_chat(user=Depends(get_current_user)):
    return create_chat(user["user_id"])

@router.get("")
def fetch_chats(user=Depends(get_current_user)):
    return get_user_chats(user["user_id"])

