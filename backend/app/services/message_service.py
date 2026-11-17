from app.db.database import get_conn
from fastapi import HTTPException, status   


def create_message(data, user_id):
    conn = get_conn()
    cur = conn.cursor()
    cur.execute("""
                SELECT id FROM chats WHERE id = %s AND user_id = %s
                """, (data.chat_id, user_id))
    chat = cur.fetchone()
    
    if not chat:
        cur.close()
        conn.close()
        raise HTTPException(status_code=status.HTTP_403_FORBIDDEN, detail="Chat not found or access denied")
        
    cur.execute("""
                INSERT INTO messages (chat_id, role, content) 
                VALUES (%s, %s, %s) RETURNING id, role, content, created_at
                """, (data.chat_id, data.role, data.content))
    
    msg = cur.fetchone()
    conn.commit()

    cur.close()
    conn.close()

    return {
        "id": msg[0],
        "role": msg[1],
        "content": msg[2],
        "created_at": msg[3]
    }   

def get_messages(chat_id, user_id, limit):
    conn = get_conn()
    cur = conn.cursor()
    cur.execute("""
                Select m.id, m.role, m.content, m.created_at
                FROM messages m
                JOIN chats c ON m.chat_id = c.id
                WHERE m.chat_id = %s AND c.user_id = %s
                ORDER BY m.created_at DESC
                LIMIT %s
                """, (chat_id, user_id, limit))
    msgs = cur.fetchall()
    msgs = msgs[::-1]  # Reverse to get chronological order

    cur.close()
    conn.close()    

    return [
        {
            "id": msg[0],
            "role": msg[1],
            "content": msg[2],
            "created_at": msg[3]
        } for msg in msgs
    ]
