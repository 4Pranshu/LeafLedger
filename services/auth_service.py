from fastapi import HTTPException, status

from core.security import hash_password, create_access_token, create_refresh_token, verify_password, verify_token
from models.nursery import Nursery
from schemas.user import CreateUser, UserResponse, LoginUser, Token
from sqlmodel import Session, select
from models.user import User


def login_user(user_data: LoginUser, session: Session):
    user: User = session.exec(select(User).where(User.email == user_data.email)).first()
    if not user:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="User not found")

    if not user.is_active:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="User account is disabled")

    is_password_correct = verify_password(user_data.password, user.hashed_password)
    if not is_password_correct:
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="Incorrect password")

    access_token = create_access_token(user.email)
    refresh_token = create_refresh_token(user.email)
    return Token(
        access_token=access_token,
        refresh_token=refresh_token,
    )


def refresh_token(token: str, session: Session) -> Token:
    email = verify_token(token)

    user = session.exec(select(User).where(User.email == email)).first()
    if not user:
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="User not found")

    if not user.is_active:
        raise HTTPException(status_code=status.HTTP_403_FORBIDDEN, detail="Inactive user")

    new_access_token = create_access_token(user.email)
    new_refresh_token = create_refresh_token(user.email)
    return Token(
        access_token=new_access_token,
        refresh_token=new_refresh_token,
    )


def create_user(user_data: CreateUser, session: Session) -> UserResponse:
    existing_email = session.exec(select(User).where(User.email == user_data.email)).first()
    if existing_email:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail="Email already registered")

    if user_data.nursery_id is not None:
        nursery = session.get(Nursery, user_data.nursery_id)
        if not nursery:
            raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Nursery not found")

    hashed_password = hash_password(user_data.password)
    new_user = User(
        email=user_data.email,
        name=user_data.name,
        hashed_password=hashed_password,
        role=user_data.role,
        nursery_id=user_data.nursery_id
    )

    session.add(new_user)
    session.commit()
    session.refresh(new_user)
    return UserResponse.model_validate(new_user)
