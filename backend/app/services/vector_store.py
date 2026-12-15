from qdrant_client import QdrantClient
from qdrant_client.models import Filter, PointStruct, Prefetch, Rrf, RrfQuery, SparseVector ,VectorParams, Distance, SparseVectorParams, Modifier, FieldCondition, MatchValue, Range
from app.services.embed_service import embed_dense, embed_sparse
from app.services.paper_service import get_chunks_to_index, get_chunks_by_ids
from app.core.config import settings


client = QdrantClient(url=settings.QDRANT_URL)
COLLECTION = "chunks"

def create_collection():
    if client.collection_exists(COLLECTION):
        return
    
    client.create_collection(
        collection_name=COLLECTION,
        vectors_config={
            "dense": VectorParams(size=384, distance=Distance.COSINE)},
        sparse_vectors_config={
            "sparse": SparseVectorParams(modifier=Modifier.IDF)
        }
    )

def index_chunks(chunks):
    text = [chunk["content"] for chunk in chunks]
    dense = embed_dense(text)
    sparse = embed_sparse(text)

    points = []
    for i in range(len(chunks)):
        chunk = chunks[i]
        points.append(
            PointStruct(id=str(chunk["id"]),
                        vector={"dense": dense[i], 
                                "sparse": SparseVector(indices=sparse[i]["indices"],
                                                        values=sparse[i]["values"])},
                        payload={
                            "paper_id": str(chunk["paper_id"]),
                            "arxiv_id": chunk["arxiv_id"],
                            "chunk_index": chunk["chunk_index"],
                            "section": chunk["section"],
                            "published_year": chunk["published_at"].year
                        }
                    )   
        )
    client.upsert(
        collection_name=COLLECTION,
        points=points
    )
    return len(points)  # Return the number of chunks indexed

def hybrid_search(question, limit=5, arxiv_id=None, published_after=None):
    q = embed_dense([question])[0]
    s = embed_sparse([question])[0]

    conditions = []
    if arxiv_id:
        conditions.append(FieldCondition(key="arxiv_id", match= MatchValue(value=arxiv_id)))
    if published_after:
        conditions.append(FieldCondition(key="published_year", range=Range(gte=published_after)))
    flt = Filter(must=conditions) if conditions else None

    res = client.query_points(
        collection_name=COLLECTION,
        prefetch=[
            Prefetch(
                query=SparseVector(indices=s["indices"], values=s["values"]),
                using="sparse",
                filter = flt,
                limit=20,
            ),
            Prefetch(
                query=q,  
                using="dense",
                filter = flt,
                limit=20,
            ),
        ],
        query=RrfQuery(rrf=Rrf(k=60)),
        limit=limit,
    )
    results = []
    for p in res.points:
        results.append({"chunk_id": p.id, "score": p.score, "arxiv_id": p.payload["arxiv_id"], "section": p.payload["section"]}) 
    return results


# if __name__ == "__main__":
    # create_collection()
    # chunks = get_chunks_to_index()
    # count = index_chunks(chunks)
    # print(count)

    # tests = [
    # ("what is IsRel token", {}),
    # ("how do models decide when to retrieve", {}),
    # ("attention mechanism", {"arxiv_id": "1706.03762"}),
    # ]
    # for q, filters in tests:
    #     result = hybrid_search(q, **filters)
    #     ids = [r["chunk_id"] for r in result]
    #     chunks = get_chunks_by_ids(ids)
    #     print("##", q)
    #     for c in chunks:
    #         print(" -", c["arxiv_id"], "IsRel" in c["content"], c["content"][:110])

    
