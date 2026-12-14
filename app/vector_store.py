
import json
from pathlib import Path

import faiss
import numpy as np


PROJECT_ROOT = Path(__file__).resolve().parent.parent
STORE_DIR = PROJECT_ROOT / "vector_store"

INDEX_PATH = STORE_DIR / "aws.index"
METADATA_PATH = STORE_DIR / "metadata.json"


def save_vector_store(chunks, embeddings, filename):

    if not chunks:
        raise ValueError("No chunks provided")

    if len(chunks) != len(embeddings):
        raise ValueError("Chunks and embeddings count mismatch")

    embeddings = np.asarray(embeddings, dtype=np.float32)

    if embeddings.ndim != 2:
        raise ValueError("Embeddings must be a 2D array")

    STORE_DIR.mkdir(parents=True, exist_ok=True)

    # Check whether a vector database already exists
    if INDEX_PATH.exists() and METADATA_PATH.exists():

        index = faiss.read_index(str(INDEX_PATH))

        with open(METADATA_PATH, "r", encoding="utf-8") as file:
            metadata = json.load(file)

        if index.ntotal != len(metadata):
            raise ValueError("FAISS index and metadata are inconsistent")

        if index.d != embeddings.shape[1]:
            raise ValueError("Embedding dimensions do not match")

    elif INDEX_PATH.exists() or METADATA_PATH.exists():

        raise ValueError(
            "Only one vector-store file exists. "
            "Please check the vector_store folder."
        )

    else:

        index = faiss.IndexFlatIP(embeddings.shape[1])
        metadata = []

    # Add new PDF embeddings without deleting existing vectors
    index.add(embeddings)

    # Add metadata for the new PDF
    for chunk in chunks:

        metadata.append({
            "chunk_id": chunk["chunk_id"],
            "text": chunk["text"],
            "start_index": chunk["start_index"],
            "end_index": chunk["end_index"],
            "filename": filename
        })

    # Save updated index
    faiss.write_index(index, str(INDEX_PATH))

    # Save updated metadata
    with open(METADATA_PATH, "w", encoding="utf-8") as file:
        json.dump(metadata, file, indent=4, ensure_ascii=False)

    return index.ntotal


def search_vector_store(query_embedding, top_k=3):

    if not INDEX_PATH.exists() or not METADATA_PATH.exists():
        raise FileNotFoundError("Vector store not found. Upload a PDF first.")

    index = faiss.read_index(str(INDEX_PATH))

    with open(METADATA_PATH, "r", encoding="utf-8") as file:
        metadata = json.load(file)

    if index.ntotal != len(metadata):
        raise ValueError("FAISS index and metadata are inconsistent")

    if index.ntotal == 0:
        return []

    query_embedding = np.asarray(
        query_embedding,
        dtype=np.float32
    )

    if query_embedding.ndim == 1:
        query_embedding = query_embedding.reshape(1, -1)

    if query_embedding.shape[1] != index.d:
        raise ValueError("Query embedding dimensions do not match")

    search_count = min(top_k, index.ntotal)

    scores, indices = index.search(query_embedding, search_count)

    results = []

    for score, idx in zip(scores[0], indices[0]):

        if idx == -1:
            continue

        item = metadata[int(idx)]

        results.append({
            "score": float(score),
            "chunk_id": item["chunk_id"],
            "filename": item["filename"],
            "text": item["text"]
        })

    return results

def delete_document_from_vector_store(filename):

    if not INDEX_PATH.exists() or not METADATA_PATH.exists():
        raise FileNotFoundError("Vector store not found.")

    index = faiss.read_index(str(INDEX_PATH))

    with open(METADATA_PATH, "r", encoding="utf-8") as metadata_file:
        metadata = json.load(metadata_file)

    if index.ntotal != len(metadata):
        raise ValueError("FAISS index and metadata are inconsistent")

    # Identify chunks belonging to the requested document
    remaining_metadata = [
        item for item in metadata
        if item["filename"].casefold() != filename.casefold()
    ]

    deleted_count = len(metadata) - len(remaining_metadata)

    if deleted_count == 0:
        return {
            "deleted": False,
            "deleted_chunks": 0,
            "message": f"Document '{filename}' was not found."
        }

    # Rebuild embeddings for the remaining documents
    if remaining_metadata:
        from app.embedding import generate_embeddings

        remaining_chunks = [
            {"text": item["text"]}
            for item in remaining_metadata
        ]

        embeddings = generate_embeddings(remaining_chunks)

        new_index = faiss.IndexFlatIP(index.d)
        new_index.add(np.asarray(embeddings, dtype=np.float32))

    else:
        # Keep an empty index with the original dimensions
        new_index = faiss.IndexFlatIP(index.d)

    if new_index.ntotal != len(remaining_metadata):
        raise ValueError("Rebuilt index and metadata are inconsistent")

    # Save rebuilt index and metadata
    faiss.write_index(new_index, str(INDEX_PATH))

    with open(METADATA_PATH, "w", encoding="utf-8") as metadata_file:
        json.dump(
            remaining_metadata,
            metadata_file,
            indent=4,
            ensure_ascii=False
        )

    return {
        "deleted": True,
        "deleted_chunks": deleted_count,
        "remaining_chunks": new_index.ntotal,
        "message": f"Document '{filename}' deleted successfully."
    }

def load_metadata():
    """Load document chunk metadata from the vector store."""

    if not METADATA_PATH.exists():
        return []

    with open(METADATA_PATH, "r", encoding="utf-8") as file:
        metadata = json.load(file)

    if not isinstance(metadata, list):
        raise ValueError("Invalid metadata format.")

    return metadata
