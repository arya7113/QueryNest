from fastembed.rerank.cross_encoder import TextCrossEncoder


model_rerank = TextCrossEncoder("Xenova/ms-marco-MiniLM-L-6-v2")  # downloads once (~80 MB)


def rerank(question, chunks, top_k=5):
    texts = [c["content"] for c in chunks]
    scores = list(model_rerank.rerank(question, texts))

    for i in range(len(chunks)):
        chunks[i]["rerank_score"] = float(scores[i])

    chunks.sort(key=lambda c: c["rerank_score"], reverse=True)
    return chunks[:top_k]


