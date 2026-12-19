import re

from app.db.database import get_conn
from fastapi import HTTPException, status 
from app.services.llm_service import generate
from app.services.retrieval_service import retrieve

def filter_cited(content, sources):
    cited = {int(n) for n in re.findall(r"\[(\d+)\]", content)}
    return [s for s in sources if s["rank"] in cited]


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

SYSTEM_PROMPT =  """You are QueryNest, an assistant that helps people understand research papers on RAG and large language models.

With each user message, the system automatically attaches excerpts retrieved from a paper database, numbered [1], [2], etc. The user did not write these excerpts and cannot see them — they only see your reply, plus links to any papers you cite. Retrieval runs on every message, so the excerpts may be irrelevant (for example, when the user is just chatting). Decide for yourself whether they are useful.
How to respond:
- Respond naturally to what the user actually said, as if the excerpts were your own private notes. Never mention the excerpts, sources, or retrieval process to the user.- When you use information from an excerpt, cite it right after that claim, like [2]. Only cite excerpts you actually used. The user sees the cited papers as links, so citations must be accurate.
- Never present your own background knowledge as if it came from the papers. If the user asks about research and the excerpts don't cover it, say so plainly.
- Be clear and concise. Use markdown when it helps readability."""

def generate_reply(chat_id: str, user_id: str):

    previous_messages = get_messages(chat_id, user_id, limit=20)
    question = previous_messages[-1]["content"]

    chunks = retrieve(question = question)
    sources = []
    citations = []
    for i, chunk in enumerate(chunks, start=1):
        sources.append(
            f"[{i}] {chunk['title']} ({chunk['arxiv_id']}), section: {chunk['section']}\n"  #string to add in reply
            f"{chunk['content']}"
        )
        citations.append({
            "rank": i, "arxiv_id": chunk['arxiv_id'], "title": chunk['title'], "section": chunk['section']
        })
    sources_text = "\n\n".join(sources)

    messages = [{"role": "system", "content": SYSTEM_PROMPT}]

    for msg in previous_messages[:-1]:
        messages.append({"role": msg["role"], "content": msg["content"]})

    messages.append({
        "role": "user",
        "content": f"[Retrieved excerpts — added by the system, not visible to the user]\n{sources_text}\n\n[User message]\n{question}",
    })

    reply_content = generate(messages)

    message = create_message(chat_id, user_id, reply_content, role="assistant")
    save_message_source(message["id"],chunks)
    
    message["sources"] = filter_cited(reply_content, citations)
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

    message_ids = [msg[0] for msg in msgs]
    grouped = {}
    if message_ids:
        cur.execute("""
                    SELECT ms.message_id, ms.rank, p.arxiv_id, p.title, ch.section
                    FROM message_sources ms
                    JOIN chunks ch ON ms.chunk_id = ch.id
                    JOIN papers p ON ch.paper_id = p.id
                    WHERE ms.message_id = ANY(%s::uuid[])
                    ORDER BY ms.rank""", (message_ids,))

        for message_id, rank, arxiv_id, title, section in cur.fetchall():
            grouped.setdefault(message_id, []).append({      #returns the list for this message, creating an empty one first if it isn't there yet. Then .append(...) adds the source to it
                "rank": rank,
                "arxiv_id": arxiv_id,
                "title": title,
                "section": section,
            })

    cur.close()
    conn.close()    

    return [
        {
            "id": msg[0],
            "role": msg[1],
            "content": msg[2],
            "created_at": msg[3],
            "sources": filter_cited(msg[2], grouped.get(msg[0],[]))   #gives the message its sources, or [] if it has none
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
