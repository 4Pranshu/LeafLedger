from fastapi import APIRouter, Depends, status
from sqlmodel import Session

from dependencies import get_current_user
from models.user import User
from database import get_session
from schemas.category import CategoryResponse, CreateCategory, UpdateCategory, AttachCategoryToPlant
from schemas.plant import PlantResponse
from services import category_service

router = APIRouter(
    prefix="/categories",
    tags=["categories"],
)


@router.get("", response_model=list[CategoryResponse], status_code=status.HTTP_200_OK)
async def get_all_categories(skip: int = 0, limit: int = 20, session: Session = Depends(get_session)):
    return category_service.get_all_categories(session, skip, limit)


@router.get("/{category_id}", response_model=CategoryResponse, status_code=status.HTTP_200_OK)
async def get_category_by_id(category_id: int, session: Session = Depends(get_session)):
    return category_service.get_category_by_id(category_id, session)


@router.post("", response_model=CategoryResponse, status_code=status.HTTP_201_CREATED)
async def create_category(category_data: CreateCategory, session: Session = Depends(get_session),
                          curr: User = Depends(get_current_user)):
    return category_service.create_category(category_data, session)


@router.patch("/{category_id}", response_model=CategoryResponse, status_code=status.HTTP_200_OK)
async def update_category(category_id: int, category_data: UpdateCategory, session: Session = Depends(get_session),
                          curr: User = Depends(get_current_user)):
    return category_service.update_category(category_id, category_data, session)


@router.delete("/{category_id}", status_code=status.HTTP_204_NO_CONTENT)
async def delete_category(category_id: int, session: Session = Depends(get_session),
                          curr: User = Depends(get_current_user)):
    return category_service.delete_category(category_id, session)


@router.post("/attatch_category", response_model=PlantResponse, status_code=status.HTTP_200_OK)
async def attach_category_to_plant(attach_category_to_plant_data: AttachCategoryToPlant,
                                   session: Session = Depends(get_session), cur: User = Depends(get_current_user)):
    return category_service.attach_category_to_plant(attach_category_to_plant_data, session)
