import arxiv
from app.services.paper_service import save_paper 

def fetch_metadata(paper):
    metadata = {
        "arxiv_id": paper.get_short_id().split("v")[0],
        "title": paper.title,
        "authors": [author.name for author in paper.authors],
        "abstract": paper.summary,
        "published_at": paper.published,
        "categories": paper.categories,
        "url": paper.entry_id,
    }
    return metadata

#run only when this file is executed directly, not when imported as a module

if __name__ == "__main__":
    client = arxiv.Client()
    search = arxiv.Search(id_list=["1706.03762", "2005.11401", "2312.10997", "2310.11511", "2401.15884", "2307.03172"])
    for result in client.results(search):
        paper = result
        metadata = fetch_metadata(paper)
        save_paper(metadata)