from app.db.database import get_conn
from fastapi import HTTPException, status   


def create_chat(user_id):
    conn = get_conn()
    cursor = conn.cursor()
    cursor.execute("INSERT INTO chats (user_id) VALUES (%s) RETURNING id, created_at", (user_id,))
    chat = cursor.fetchone()
    conn.commit()

    cursor.close()
    conn.close()

    return {
        "id": chat[0],
        "created_at": chat[1]
    }

def create_chat_with_first_message(user_id, content):
    conn = get_conn()
    cur = conn.cursor()

    try:
        # Create a new chat
        cur.execute("INSERT INTO chats (user_id, title) VALUES (%s, %s) RETURNING id, title, created_at", (user_id, content[:60]))
        chat = cur.fetchone()

        # Create the first message in the chat
        cur.execute("INSERT INTO messages (chat_id, role, content) VALUES (%s, 'user' , %s) RETURNING id, role, content, created_at", (chat[0], content))
        msg = cur.fetchone()
        
        conn.commit()

    except Exception as e:
        conn.rollback()
        raise e
    
    finally:
        cur.close()
        conn.close()

    return {
        "chat": {
            "id": chat[0],
            "title": chat[1],
            "created_at": chat[2]
        },
        "message": {
            "id": msg[0],
            "role": msg[1],
            "content": msg[2],
            "created_at": msg[3]
        }
    }

def get_user_chats(user_id):
    conn = get_conn()
    cursor = conn.cursor()
    cursor.execute("""SELECT id, title, created_at 
                   FROM chats WHERE user_id = %s 
                   ORDER BY created_at DESC""", (user_id,))
    chats = cursor.fetchall()

    cursor.close()
    conn.close()

    return [{"id": chat[0], 
             "title": chat[1], 
             "created_at": chat[2]} for chat in chats]

def delete_chat(chat_id, user_id):
    conn = get_conn()
    cursor = conn.cursor()
    cursor.execute("DELETE FROM chats WHERE id = %s AND user_id = %s RETURNING id", (chat_id, user_id))
    deleted_chat = cursor.fetchone()
    conn.commit()

    cursor.close()
    conn.close()

    if deleted_chat:
        return {"message": f"Chat {deleted_chat[0]} deleted for user {user_id}"}
    else:
        raise HTTPException(status_code=status.HTTP_403_FORBIDDEN, detail="Chat not found or access denied")