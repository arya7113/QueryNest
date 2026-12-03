from app.db.database import get_conn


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