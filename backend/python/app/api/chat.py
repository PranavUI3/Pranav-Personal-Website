
from fastapi import APIRouter

from app.schemas.request import ChatRequest
from app.schemas.response import ChatResponse

router = APIRouter()


@router.post("/chat", response_model=ChatResponse)
async def chat(request: ChatRequest):

    return ChatResponse(
        success=True,
        conversation_id=request.conversation_id,
        answer=f"Pranav AI received your question: {request.question}",
        agent="mock_agent"
    )
