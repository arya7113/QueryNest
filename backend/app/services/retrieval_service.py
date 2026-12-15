from app.services.vector_store import hybrid_search
from app.services.paper_service import get_chunks_by_ids
from app.services.reranker_service import rerank


def retrieve(question, top_k=5, candidates=20, arxiv_id=None, published_after=None):
    result = hybrid_search(
        question,
        limit=candidates,
        arxiv_id=arxiv_id,
        published_after=published_after,
    )

    if not result:
        return []

    ids = [r["chunk_id"] for r in result]
    chunks = get_chunks_by_ids(ids)

    return rerank(question, chunks, top_k=top_k)


if __name__ == "__main__":
    tests = [
        ("what is IsRel token", {}),
        ("how do models decide when to retrieve", {}),
        ("attention mechanism", {"arxiv_id": "1706.03762"}),
    ]
    for q, filters in tests:
        print("##", q)
        for c in retrieve(q, **filters):
            print(" -", round(c["rerank_score"], 2), c["arxiv_id"], c["section"], "|", c["content"][:90])

