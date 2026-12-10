from app.services.paper_service import get_papers_to_chunk, mark_failed, save_chunks
from bs4 import BeautifulSoup
import re
import tiktoken

encoding = tiktoken.get_encoding("cl100k_base") 

def html_parser(html_content):
    soup = BeautifulSoup(html_content, 'html.parser')

    for m in soup.find_all('math'):
        alt = m.get("alttext", "")
        if len(alt) <= 200:
            m.replace_with(alt)
        else:
            anno = m.find_all(['annotation', 'annotation-xml'])
            for a in anno:
                a.decompose()
            m.replace_with(m.get_text(" ", strip=True))

            
            

    results = []
    sections = soup.select('section.ltx_section')

    for section in sections:
        heading = section.find('h2')
        title = heading.get_text(" ", strip=True) if heading else ""
        paras = section.find_all('p', class_='ltx_p')
        text = ' '.join([p.get_text(" ", strip=True) for p in paras])
        if not text:
            continue
        results.append({"section": title, "text": text})
    return results

def sentence_splitter(text):
    sentences = re.split(r"(?<=[.!?])\s+", text)
   
    return [s.strip() for s in sentences if len(s.strip()) > 3]

def token_count(text):
    return len(encoding.encode(text))

def chunk_sections(text, max_length=500, overlap=2):
    sentences = sentence_splitter(text)
    chunks = []
    current_chunk = []
    for sentence in sentences:
        candidate = ' '.join(current_chunk + [sentence])
        if token_count(candidate) > max_length and current_chunk:
            content = ' '.join(current_chunk)
            chunks.append({"content": content, "token_count": token_count(content)})
            current_chunk = current_chunk[-overlap:]  # Start new chunk with the last 2 sentence
        current_chunk.append(sentence)
    if current_chunk:
        content = ' '.join(current_chunk)
        chunks.append({"content": content, "token_count": token_count(content)})
    return chunks


if __name__ == "__main__":
    # with open("data/raw/1706.03762.html", "r", encoding="utf-8") as f:
    #     html_content = f.read()
    # for s in html_parser(html_content):
    #     for i,c in enumerate(chunk_sections(s["text"])):
    #         print(f"Section: {s['section']}, Chunk {i+1}: {c['content'][:50]}..., Token Count: {c['token_count']}")

    for paper_id, arxiv_id in get_papers_to_chunk():
        try:
            with open(f"data/raw/{arxiv_id}.html", "r", encoding="utf-8") as f:
                html_content = f.read()
            sections = html_parser(html_content)
            all_chunks = []
            chunks_index = 0
            for section in sections:
                section_chunks = chunk_sections(section["text"])
                for chunk in section_chunks:
                    all_chunks.append({
                        "content": chunk["content"],
                        "chunk_index": chunks_index,
                        "section": section["section"],
                        "token_count": chunk["token_count"]
                    })
                    chunks_index += 1
                
            save_chunks(paper_id, all_chunks)
            print(f"Successfully processed paper {arxiv_id} with {len(all_chunks)} chunks.")
        except Exception as e:
            print(f"Error processing paper {arxiv_id}: {e}")
            mark_failed(paper_id)  # Mark the paper as failed in the database
