from app.db.database import get_conn

def get_or_create_user(email, name, avatar, provider_id):
    conn = get_conn()
    cur = conn.cursor()

    cur.execute("SELECT id FROM users WHERE email=%s", (email,))
    user = cur.fetchone()

    if user:
        user_id = user[0]
    
    else:
        cur.execute(
            """
            INSERT INTO users (email, name, avatar_url, provider, provider_id)
            VALUES (%s, %s, %s, %s, %s)
            RETURNING id
            """,
            (email, name, avatar, "google", provider_id),
        )
        user_id = cur.fetchone()[0]
        conn.commit()
    cur.close()
    conn.close()
    return user_id

