from fastapi import HTTPException, status

from core.security import hash_password
from enums.role import Role
from models.nursery import Nursery
from schemas.user import CreateUser, UserResponse
from sqlmodel import Session, select
from models.user import User


def create_user(user_data: CreateUser, session: Session) -> UserResponse:
    if user_data.role == Role.USER:
        raise HTTPException(status_code=status.HTTP_403_FORBIDDEN,
                            detail="You don't have permission to perform this action")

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
