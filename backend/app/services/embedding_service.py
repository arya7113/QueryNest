from fastembed import TextEmbedding, SparseTextEmbedding

model_dense = TextEmbedding("BAAI/bge-small-en-v1.5")  # downloads the model once (~70 MB)
model_sparse = SparseTextEmbedding("Qdrant/bm25")


def embed_dense(texts):
    vectors = list(model_dense.embed(texts))
    for i in range(len(vectors)):
        vectors[i] = vectors[i].tolist()
    return vectors
    

def embed_sparse(texts):
    vectors = list(model_sparse.embed(texts))
    for i in range(len(vectors)):
        item = vectors[i]
        vectors[i] = {
            "indices": item.indices.tolist(),
            "values": item.values.tolist()  
        }
    return vectors
        
    