
from fastapi import APIRouter, HTTPException
from pydantic import BaseModel

from app.llm import generate_answer

router = APIRouter(
    prefix="/chat",
    tags=["General Gemini Assistant"]
)


class ChatRequest(BaseModel):
    query: str


@router.post("/")
def general_chat(request: ChatRequest):

    if not request.query.strip():
        raise HTTPException(
            status_code=400,
            detail="Question cannot be empty"
        )

    messages = [
        {
            "role": "system",
            "content": (
                "You are a helpful general AI assistant. "
                "Answer questions clearly and accurately. "
                "Do not claim to have searched uploaded documents."
            )
        },
        {
            "role": "user",
            "content": request.query
        }
    ]

    try:
        answer = generate_answer(messages)

        return {
            "question": request.query,
            "answer": answer,
            "mode": "general_gemini"
        }

    except Exception as error:
        print("GEMINI ERROR:", repr(error))

        raise HTTPException(
            status_code=502,
            detail=str(error)
        )
