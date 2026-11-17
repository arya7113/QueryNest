from app.db.database import get_conn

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