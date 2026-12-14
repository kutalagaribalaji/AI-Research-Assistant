
from app.bm25_search import bm25_search
from app.embedding import generate_embeddings
from app.vector_store import search_vector_store


def reciprocal_rank_fusion(
    bm25_results,
    faiss_results,
    top_k=5,
    k=60
):
    """Combine BM25 and FAISS rankings using RRF."""

    fused_results = {}

    search_results = [
        bm25_results,
        faiss_results
    ]

    for results in search_results:

        for rank, item in enumerate(results, start=1):

            key = (
                item["filename"],
                item["chunk_id"]
            )

            if key not in fused_results:
                fused_results[key] = {
                    "filename": item["filename"],
                    "chunk_id": item["chunk_id"],
                    "text": item["text"],
                    "rrf_score": 0.0
                }

            fused_results[key]["rrf_score"] += (
                1.0 / (k + rank)
            )

    ranked_results = sorted(
        fused_results.values(),
        key=lambda item: item["rrf_score"],
        reverse=True
    )

    return ranked_results[:top_k]


def hybrid_search(query: str, top_k: int = 5):

    if not query.strip():
        return []

    # Step 1: BM25 keyword search
    keyword_results = bm25_search(
        query,
        top_k=top_k
    )

    # Step 2: FAISS semantic search
    query_embedding = generate_embeddings([
        {"text": query}
    ])

    semantic_results = search_vector_store(
        query_embedding,
        top_k=top_k
    )

    # Step 3: Combine both search results
    results = reciprocal_rank_fusion(
        keyword_results,
        semantic_results,
        top_k=top_k
    )

    return results
