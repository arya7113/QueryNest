from qdrant_client import QdrantClient
from qdrant_client.models import PointStruct, SparseVector ,VectorParams, Distance, SparseVectorParams, Modifier
from app.services.embed_service import embed_dense, embed_sparse
from app.services.paper_service import get_chunks_to_index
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
                            "section": chunk["section"]
                        }
                    )   
        )
    client.upsert(
        collection_name=COLLECTION,
        points=points
    )
    return len(points)  # Return the number of chunks indexed


if __name__ == "__main__":
    create_collection()
    chunks = get_chunks_to_index()
    count = index_chunks(chunks)
    print(count)

    # s = embed_sparse(["what is IsRel token"])[0]
    # res = client.query_points(collection_name=COLLECTION, query=SparseVector(indices=s["indices"], values=s["values"]), using="sparse", limit=3)
    # for p in res.points:
    #     print(p.score, p.payload["arxiv_id"],p.payload["section"])

