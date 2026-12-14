
import re

from rank_bm25 import BM25Okapi
from app.vector_store import load_metadata


def tokenize(text: str):
    """Convert text into lowercase searchable words."""
    return re.findall(r"\b\w+\b", text.lower())


def build_bm25_index():
    """Build BM25 index using stored document chunks."""

    metadata = load_metadata()

    if not metadata:
        return None, []

    documents = [
        item for item in metadata
        if item.get("text")
    ]

    if not documents:
        return None, []

    tokenized_documents = [
        tokenize(item["text"])
        for item in documents
    ]

    bm25 = BM25Okapi(tokenized_documents)

    return bm25, documents


def bm25_search(query: str, top_k: int = 3):
    """Search document chunks using BM25."""

    if not query.strip():
        return []

    bm25, documents = build_bm25_index()

    if bm25 is None:
        return []

    query_tokens = tokenize(query)

    if not query_tokens:
        return []

    scores = bm25.get_scores(query_tokens)

    ranked_indices = sorted(
        range(len(scores)),
        key=lambda index: scores[index],
        reverse=True
    )

    results = []

    for index in ranked_indices:

        if scores[index] <= 0:
            continue

        item = documents[index]

        results.append({
            "score": float(scores[index]),
            "chunk_id": item["chunk_id"],
            "filename": item["filename"],
            "text": item["text"]
        })

        if len(results) >= top_k:
            break

    return results
