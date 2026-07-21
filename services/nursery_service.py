from datetime import datetime, timezone

from sqlmodel import Session, select
from fastapi import status, HTTPException

from enums.role import Role
from models.user import User
from models.nursery import Nursery
from schemas.nursery import NurseryResponse, CreateNursery, UpdateNursery


def get_all_nurseries(session: Session, skip: int = 0, limit: int = 20) -> list[NurseryResponse]:
    nurseries = session.exec(select(Nursery).offset(skip).limit(limit)).all()
    return [NurseryResponse.model_validate(nursery) for nursery in nurseries]


def get_nursery_by_id(nursery_id: int, session: Session) -> NurseryResponse:
    nursery = session.get(Nursery, nursery_id)
    if not nursery:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Nursery not found")
    return NurseryResponse.model_validate(nursery)


def create_nursery(nursery_data: CreateNursery, session: Session, curr: User) -> NurseryResponse:
    if curr.role == Role.USER:
        raise HTTPException(status_code=status.HTTP_403_FORBIDDEN,
                            detail="You don't have permission to perform this action")

    existing_email = session.exec(select(Nursery).where(Nursery.email == nursery_data.email)).first()
    if existing_email:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail="Nursery email already registered")

    nursery = Nursery.model_validate(nursery_data)
    session.add(nursery)
    session.commit()
    session.refresh(nursery)
    return NurseryResponse.model_validate(nursery)


def update_nursery(nursery_id: int, nursery_data: UpdateNursery, session: Session, curr: User) -> NurseryResponse:
    if curr.role == Role.USER:
        raise HTTPException(status_code=status.HTTP_403_FORBIDDEN,
                            detail="You don't have permission to perform this action")

    nursery = session.get(Nursery, nursery_id)
    if not nursery:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Nursery not found")

    if not nursery.is_active:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail="Nursery is inactive")

    updated_nursery = nursery_data.model_dump(exclude_unset=True)

    for key, value in updated_nursery.items():
        setattr(nursery, key, value)

    nursery.updated_at = datetime.now(timezone.utc)
    session.commit()
    session.refresh(nursery)
    return NurseryResponse.model_validate(nursery)


def delete_nursery(nursery_id: int, session: Session, curr: User):
    if curr.role == Role.USER:
        raise HTTPException(status_code=status.HTTP_403_FORBIDDEN,
                            detail="You don't have permission to perform this action")

    nursery = session.get(Nursery, nursery_id)
    if not nursery:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Nursery not found")

    session.delete(nursery)
    session.commit()
