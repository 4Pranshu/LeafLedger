from fastapi import APIRouter, Depends,status

from sqlmodel import Session
from database import get_session
from schemas.user import CreateUser, UserResponse
from services import auth_service

router = APIRouter(
    prefix="/auth",
    tags=["auth"],
)


@router.post("/create_user", response_model=UserResponse, status_code=status.HTTP_201_CREATED)
async def create_user(user_data: CreateUser, session: Session = Depends(get_session)):
    return auth_service.create_user(user_data, session)
