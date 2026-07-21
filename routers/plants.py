from fastapi import APIRouter, Depends, status
from sqlmodel import Session

from database import get_session
from dependencies import get_current_user
from schemas.plant import CreatePlant, PlantResponse, UpdatePlant
from models.user import User
from services import plant_service

router = APIRouter(
    prefix="/plants",
    tags=["plants"],
)


@router.get("", response_model=list[PlantResponse], status_code=status.HTTP_200_OK)
async def get_all_plants(skip: int = 0, limit: int = 20, session: Session = Depends(get_session)):
    return plant_service.get_all_plants(session, skip, limit)


@router.get("/{plant_id}", response_model=PlantResponse, status_code=status.HTTP_200_OK)
async def get_plant_by_id(plant_id: int, session: Session = Depends(get_session)):
    return plant_service.get_plant_by_id(plant_id, session)


@router.post("", response_model=PlantResponse, status_code=status.HTTP_201_CREATED)
async def create_plant(plant_data: CreatePlant, session: Session = Depends(get_session),
                       curr: User = Depends(get_current_user)):
    return plant_service.create_plant(plant_data, session, curr)


@router.patch("/{plant_id}", response_model=PlantResponse, status_code=status.HTTP_200_OK)
async def update_plant(plant_id: int, plant_data: UpdatePlant, session: Session = Depends(get_session),
                       curr: User = Depends(get_current_user)):
    return plant_service.update_plant(plant_id, plant_data, session, curr)


@router.delete("/{plant_id}", status_code=status.HTTP_204_NO_CONTENT)
async def delete_plant(plant_id: int, session: Session = Depends(get_session), curr: User = Depends(get_current_user)):
    return plant_service.delete_plant(plant_id, session)
