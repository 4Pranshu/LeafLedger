from fastapi import APIRouter, Depends, status
from sqlmodel import Session

from database import get_session
from models.plants import CreatePlant, PlantResponse, CategoryResponse, CreateCategoryPlant, AttachCategoryToPlant
from services import plant_service

router = APIRouter(
    prefix="/plants",
    tags=["plants"],
)


@router.get("/", response_model=list[PlantResponse], status_code=status.HTTP_200_OK)
async def root(session: Session = Depends(get_session)):
    return plant_service.get_all_plants(session)


@router.post("/", response_model=PlantResponse, status_code=status.HTTP_201_CREATED)
async def create_plant(plant_data: CreatePlant, session: Session = Depends(get_session)):
    return plant_service.create_plant(plant_data, session)


@router.get("/categories/", response_model=list[CategoryResponse], status_code=status.HTTP_200_OK)
async def get_all_categories(session: Session = Depends(get_session)):
    return plant_service.get_all_categories(session)


@router.post("/category/", response_model=CategoryResponse, status_code=status.HTTP_201_CREATED)
async def create_category(category_data: CreateCategoryPlant, session: Session = Depends(get_session)):
    return plant_service.create_category(category_data, session)


@router.post("/attatch_category/", response_model=PlantResponse, status_code=status.HTTP_200_CREATED)
async def attach_category_to_plant(attachCategoryToPlant_data: AttachCategoryToPlant,session: Session = Depends(get_session)):
    return plant_service.attach_category_to_plant(attach_category_to_plant,session)
