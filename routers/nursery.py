from fastapi import APIRouter, status, Depends
from sqlmodel import Session
from services import nursery_service
from dependencies import get_current_user
from models.user import User
from database import get_session
from schemas.nursery import NurseryResponse, CreateNursery

router = APIRouter(
    prefix="/nursery",
    tags=["nursery"],
)


@router.post("/create_nursery", response_model=NurseryResponse, status_code=status.HTTP_201_CREATED)
async def create_nursery(nursery_data: CreateNursery, session: Session = Depends(get_session),
                         current_user: User = Depends(get_current_user)):
    return nursery_service.create_nursery(nursery_data, session, current_user)
