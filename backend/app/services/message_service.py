from app.db.database import get_conn
from fastapi import HTTPException, status 
from app.services.llm_service import generate
from app.services.retrieval_service import retrieve


def create_message(chat_id, user_id, content, role="user"):
    conn = get_conn()
    cur = conn.cursor()
    cur.execute("""
                SELECT id FROM chats WHERE id = %s AND user_id = %s
                """, (chat_id, user_id))
    chat = cur.fetchone()
    
    if not chat:
        cur.close()
        conn.close()
        raise HTTPException(status_code=status.HTTP_403_FORBIDDEN, detail="Chat not found or access denied")
        
    cur.execute("""
                INSERT INTO messages (chat_id, role, content) 
                VALUES (%s, %s, %s) RETURNING id, role, content, created_at
                """, (chat_id, role, content))
    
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

SYSTEM_PROMPT = """You are QueryNest, an assistant that answers questions about RAG and LLM research papers.

Rules:
- Answer ONLY using the sources provided in the user's message.
- Cite sources inline with their number, like [1] or [2][3].
- If the sources do not contain the answer, say "I don't know based on the available papers." Do not make things up.
- Be concise and clear."""

def generate_reply(chat_id: str, user_id: str):

    previous_messages = get_messages(chat_id, user_id, limit=20)
    question = previous_messages[-1]["content"]

    chunks = retrieve(question = question)
    sources = []
    for i, chunk in enumerate(chunks, start=1):
        sources.append(
            f"[{i}] {chunk['title']} ({chunk['arxiv_id']}), section: {chunk['section']}\n"
            f"{chunk['content']}"
        )
    sources_text = "\n\n".join(sources)

    messages = [{"role": "system", "content": SYSTEM_PROMPT}]

    for msg in previous_messages[:-1]:
        messages.append({"role": msg["role"], "content": msg["content"]})

    messages.append({
        "role": "user",
        "content": f"Sources:\n{sources_text}\n\nQuestion: {question}",
    })

    reply_content = generate(messages)

    message = create_message(chat_id, user_id, reply_content, role="assistant")
    save_message_source(message["id"],chunks)

    return message

    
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

def save_message_source(message_id, chunks):
    conn = get_conn()
    cur = conn.cursor()
    for i,chunk in enumerate(chunks, start=1):
        cur.execute("""
        INSERT INTO message_sources (message_id, chunk_id, rank, score)
        VALUES(%s, %s, %s, %s)""", (message_id, chunk["id"], i, chunk["rerank_score"] ))
    conn.commit()
    cur.close()
    conn.close()
