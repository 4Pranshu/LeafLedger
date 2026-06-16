from fastapi import APIRouter, Depends, status
from sqlmodel import Session

from database import get_session
from schemas.plant import CreatePlant, PlantResponse, UpdatePlant
from schemas.category import CategoryResponse, CreateCategory, AttachCategoryToPlant, UpdateCategory
from services import plant_service

router = APIRouter(
    prefix="/plants",
    tags=["plants"],
)


@router.get("/", response_model=list[PlantResponse], status_code=status.HTTP_200_OK)
async def root(session: Session = Depends(get_session)):
    return plant_service.get_all_plants(session)


@router.get("/{plant_id}", response_model=PlantResponse, status_code=status.HTTP_200_OK)
async def get_plant_by_id(plant_id: int, session: Session = Depends(get_session)):
    return plant_service.get_plant_by_id(plant_id, session)


@router.post("/", response_model=PlantResponse, status_code=status.HTTP_201_CREATED)
async def create_plant(plant_data: CreatePlant, session: Session = Depends(get_session)):
    return plant_service.create_plant(plant_data, session)


@router.patch("/{plant_id}", response_model=PlantResponse, status_code=status.HTTP_200_OK)
async def update_plant(plant_id: int, plant_data: UpdatePlant, session: Session = Depends(get_session)):
    return plant_service.update_plant(plant_id, plant_data, session)


@router.delete("/{plant_id}", status_code=status.HTTP_204_NO_CONTENT)
async def delete_plant(plant_id: int, session: Session = Depends(get_session)):
    return plant_service.delete_plant(plant_id, session)


@router.get("/categories", response_model=list[CategoryResponse], status_code=status.HTTP_200_OK)
async def get_all_categories(session: Session = Depends(get_session)):
    return plant_service.get_all_categories(session)


@router.get("/categories/{category_id}", response_model=CategoryResponse, status_code=status.HTTP_200_OK)
async def get_category_by_id(category_id: int, session: Session = Depends(get_session)):
    return plant_service.get_category_by_id(category_id, session)


@router.post("/category", response_model=CategoryResponse, status_code=status.HTTP_201_CREATED)
async def create_category(category_data: CreateCategory, session: Session = Depends(get_session)):
    return plant_service.create_category(category_data, session)


@router.patch("/{category_id}", response_model=CategoryResponse, status_code=status.HTTP_200_OK)
async def update_category(category_id: int, category_data: UpdateCategory, session: Session = Depends(get_session)):
    return plant_service.update_category(category_id, category_data, session)


@router.delete("/{category_id}", status_code=status.HTTP_204_NO_CONTENT)
async def delete_category(category_id: int, session: Session = Depends(get_session)):
    return plant_service.delete_category(category_id, session)


@router.post("/attatch_category", response_model=PlantResponse, status_code=status.HTTP_200_OK)
async def attach_category_to_plant(attach_category_to_plant_data: AttachCategoryToPlant,
                                   session: Session = Depends(get_session)):
    return plant_service.attach_category_to_plant(attach_category_to_plant_data, session)
