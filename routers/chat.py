from fastapi import APIRouter, Depends, status
from sqlmodel import Session

from database import get_session
from dependencies import get_current_user
from models.user import User
from schemas.chat import ChatRequest, ChatResponse
from services import rag_service

router = APIRouter(
    prefix="/chat",
    tags=["chatbot"],
)


@router.post("", response_model=ChatResponse, status_code=status.HTTP_200_OK)
async def chat(
    request: ChatRequest,
    session: Session = Depends(get_session),
    curr: User = Depends(get_current_user),
):
    result = rag_service.chat(request.question, session)
    return ChatResponse(answer=result["answer"], sources=result["sources"])
