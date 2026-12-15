from app.db.database import get_conn
from psycopg2.extras import RealDictCursor


def save_paper(metadata):
    conn = get_conn()
    cur = conn.cursor()
    cur.execute("""
                INSERT INTO papers (arxiv_id, title, authors, abstract, published_at, categories, url) 
                VALUES (%s, %s, %s, %s, %s, %s, %s) on CONFLICT (arxiv_id) DO NOTHING RETURNING id
                """, (metadata["arxiv_id"], metadata["title"], metadata["authors"], metadata["abstract"], metadata["published_at"], metadata["categories"], metadata["url"]))
    
    paper = cur.fetchone()
    if not paper:
        cur.close()
        conn.close()
        return None  # Paper already exists, no new ID returned
    
    paper_id = paper[0]
    conn.commit()

    cur.close()
    conn.close()

    return paper_id #return id for the newly inserted paper that goes into the chunks table later on

def get_papers_to_download():
    conn = get_conn()
    cur = conn.cursor()
    cur.execute("""
                SELECT arxiv_id FROM papers WHERE source_type IS NULL""")
    paper = cur.fetchall()
    cur.close()
    conn.close()

    return [p[0] for p in paper] # Return a list of arxiv_ids to download or an empty list if no papers are found

def mark_downloaded(arxiv_id):
    conn = get_conn()
    cur = conn.cursor()
    cur.execute("""
                UPDATE papers SET source_type = 'html' WHERE arxiv_id = %s
                """, (arxiv_id,))
    
    conn.commit()
    cur.close()
    conn.close()


def get_papers_to_chunk():
    conn = get_conn()
    cur = conn.cursor()
    cur.execute("""
                SELECT id, arxiv_id FROM papers WHERE status = 'pending' AND source_type IS NOT NULL
                """)
    papers = cur.fetchall()
    cur.close()
    conn.close()

    return papers  # Return a list of tuples (id, arxiv_id) for papers to chunk or an empty list if no papers are found


def save_chunks(paper_id, chunks):
    conn = get_conn()
    cur = conn.cursor()
    for chunk in chunks:
        cur.execute("""
                    INSERT INTO chunks (paper_id, content, chunk_index, section, token_count) 
                    VALUES (%s, %s, %s, %s, %s)
                    """, (paper_id, chunk["content"], chunk["chunk_index"], chunk["section"], chunk["token_count"]))
    cur.execute("""
                UPDATE papers SET status = 'processed' WHERE id = %s
                """, (paper_id,))

    conn.commit()
    cur.close()
    conn.close()

def mark_failed(paper_id):
    conn = get_conn()
    cur = conn.cursor()
    cur.execute("""
                UPDATE papers SET status = 'failed' WHERE id = %s
                """, (paper_id,))
    
    conn.commit()
    cur.close()
    conn.close()

def get_chunks_to_index():
    conn = get_conn()
    cur = conn.cursor(cursor_factory=RealDictCursor)
    cur.execute("""
                SELECT chunks.id, chunks.paper_id, papers.arxiv_id, chunks.content, chunks.chunk_index, chunks.section, papers.published_at FROM chunks JOIN papers ON chunks.paper_id = papers.id
                """)
    chunks = cur.fetchall()
    cur.close()
    conn.close()
    return chunks  

def get_chunks_by_ids(ids):
    conn = get_conn()
    cur = conn.cursor(cursor_factory=RealDictCursor)
    cur.execute("""
                    SELECT chunks.id, chunks.content, chunks.section, chunks.chunk_index,
                        papers.arxiv_id, papers.title
                    FROM chunks
                    JOIN papers ON chunks.paper_id = papers.id
                    WHERE chunks.id = ANY(%s::uuid[])
                """, (ids,))
    chunks = cur.fetchall()
    cur.close()
    conn.close()

    by_ids = {chunk["id"]:chunk for chunk in chunks}
    ordered = []
    for i in ids:
        ordered.append(by_ids[i])
    return ordered