from fastapi import APIRouter, HTTPException
from app.schemas.chat import ChatRequest
from app.services.rag_service import answer

router = APIRouter(prefix="/chat", tags=["AI Chat"])

@router.post("/ask")
def ask_ai(request: ChatRequest):
    try:
        return answer(request.question, request.top_k)
    except Exception as exc:
        raise HTTPException(503, f"AI request failed: {exc}")
