from fastapi import APIRouter, status, Depends
from sqlmodel import Session

from services import nursery_service
from dependencies import get_current_user
from models.user import User
from database import get_session
from schemas.nursery import NurseryResponse, CreateNursery, UpdateNursery

router = APIRouter(
    prefix="/nursery",
    tags=["nursery"],
)


@router.get("", response_model=list[NurseryResponse], status_code=status.HTTP_200_OK)
async def get_all_nurseries(skip: int = 0, limit: int = 20, session: Session = Depends(get_session)):
    return nursery_service.get_all_nurseries(session, skip, limit)


@router.get("/{nursery_id}", response_model=NurseryResponse, status_code=status.HTTP_200_OK)
async def get_nursery_by_id(nursery_id: int, session: Session = Depends(get_session)):
    return nursery_service.get_nursery_by_id(nursery_id, session)


@router.post("/create_nursery", response_model=NurseryResponse, status_code=status.HTTP_201_CREATED)
async def create_nursery(nursery_data: CreateNursery, session: Session = Depends(get_session),
                         curr: User = Depends(get_current_user)):
    return nursery_service.create_nursery(nursery_data, session, curr)


@router.patch("/{nursery_id}", response_model=NurseryResponse, status_code=status.HTTP_200_OK)
async def update_nursery(nursery_id: int, nursery_data: UpdateNursery, session: Session = Depends(get_session),
                         curr: User = Depends(get_current_user)):
    return nursery_service.update_nursery(nursery_id, nursery_data, session, curr)


@router.delete("/{nursery_id}", status_code=status.HTTP_204_NO_CONTENT)
async def delete_nursery(nursery_id: int, session: Session = Depends(get_session),
                         curr: User = Depends(get_current_user)):
    return nursery_service.delete_nursery(nursery_id, session, curr)
