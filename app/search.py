
from fastapi import APIRouter, HTTPException
from pydantic import BaseModel, Field

from app.embedding import generate_embeddings
from app.vector_store import search_vector_store

router = APIRouter(
    prefix="/search",
    tags=["Semantic Search"]
)


class SearchRequest(BaseModel):
    query: str
    top_k: int = Field(default=3, ge=1, le=10)


@router.post("/")
def search_documents(request: SearchRequest):

    if not request.query.strip():
        raise HTTPException(
            status_code=400,
            detail="Search query cannot be empty"
        )

    try:
        # Convert question into an embedding
        query_chunks = [
            {"text": request.query}
        ]

        query_embedding = generate_embeddings(query_chunks)

        # Search FAISS database
        results = search_vector_store(
            query_embedding,
            top_k=request.top_k
        )

        return {
            "query": request.query,
            "total_results": len(results),
            "results": results
        }

    except FileNotFoundError as error:
        raise HTTPException(
            status_code=404,
            detail=str(error)
        )
