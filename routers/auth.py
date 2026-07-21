from fastapi import APIRouter, Depends, status

from sqlmodel import Session
from database import get_session
from schemas.user import CreateUser, UserResponse, Token, LoginUser, RefreshRequest
from services import auth_service

router = APIRouter(
    prefix="/auth",
    tags=["auth"],
)


@router.post("/login", response_model=Token)
async def login_user(user_data: LoginUser, session: Session = Depends(get_session)):
    return auth_service.login_user(user_data, session)


@router.post("/refresh", response_model=Token)
async def refresh_token(request: RefreshRequest, session: Session = Depends(get_session)):
    return auth_service.refresh_token(request.refresh_token, session)


@router.post("/create_user", response_model=UserResponse, status_code=status.HTTP_201_CREATED)
async def create_user(user_data: CreateUser, session: Session = Depends(get_session)):
    return auth_service.create_user(user_data, session)

