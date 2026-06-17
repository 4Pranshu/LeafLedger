from sqlmodel import Session
from fastapi import status, HTTPException
from enums.role import Role
from models.user import User

from schemas.nursery import NurseryResponse, CreateNursery


def create_nursery(nursery_data: CreateNursery, session: Session, current_user: User) -> NurseryResponse:
    if current_user.role == Role.USER:
        raise HTTPException(status_code=status.HTTP_403_FORBIDDEN,
                            detail="You don't have permission to perform this action")


