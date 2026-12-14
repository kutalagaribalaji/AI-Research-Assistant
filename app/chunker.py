
from typing import List, Dict


def split_text(
    text: str,
    chunk_size: int = 1000,
    overlap: int = 200
) -> List[Dict]:

    if not text or not text.strip():
        return []

    if chunk_size <= 0:
        raise ValueError("Chunk size must be positive")

    if overlap < 0 or overlap >= chunk_size:
        raise ValueError("Overlap must be between 0 and chunk size")

    chunks = []

    start = 0
    chunk_number = 1

    while start < len(text):

        end = min(start + chunk_size, len(text))

        chunk_text = text[start:end].strip()

        if chunk_text:
            chunks.append({
                "chunk_id": chunk_number,
                "text": chunk_text,
                "start_index": start,
                "end_index": end
            })

            chunk_number += 1

        start += chunk_size - overlap

    return chunks
