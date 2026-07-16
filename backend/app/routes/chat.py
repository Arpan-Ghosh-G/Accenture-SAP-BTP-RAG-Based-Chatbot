from fastapi import APIRouter
from app.models.schemas import ChatRequest, ChatResponse
from app.services.rag_pipeline import answer_question

router = APIRouter()


@router.post("/chat", response_model=ChatResponse)
async def chat(request: ChatRequest):
    result = answer_question(request.question)
    return ChatResponse(**result)
