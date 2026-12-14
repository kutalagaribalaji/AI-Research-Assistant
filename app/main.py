
from fastapi import FastAPI
from pydantic import BaseModel
from app.chat import router as chat_router
from app.document import router
from app.search import router as search_router
from app.rag import router as rag_router

app = FastAPI(
    title="AI Research Assistant",
    description="Multi-Agent AI Document Assistant",
    version="1.0.0"
)

app.include_router(router)
app.include_router(search_router)
app.include_router(rag_router)
app.include_router(chat_router)


class HealthResponse(BaseModel):
    status: str
    message: str


@app.get("/", response_model=HealthResponse)
def home():
    return HealthResponse(
        status="success",
        message="AI Research Assistant is running!"
    )


@app.get("/health")
def health_check():
    return {"status": "healthy"}
