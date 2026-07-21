from models.user import User
from fastapi import HTTPException, status
from sqlmodel import Session, select

from schemas.plant import CreatePlant, PlantResponse, UpdatePlant
from models.plant import Plant
from repositories.category_repository import chk_category_exist


def get_all_plants(session: Session, skip: int = 0, limit: int = 20) -> list[PlantResponse]:
    plants = session.exec(select(Plant).offset(skip).limit(limit)).all()
    return [PlantResponse.model_validate(plant) for plant in plants]


def get_plant_by_id(plant_id: int, session: Session) -> PlantResponse:
    plant = session.get(Plant, plant_id)
    if not plant:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Plant not found")
    return PlantResponse.model_validate(plant)


def create_plant(plant_data: CreatePlant, session: Session, curr: User) -> PlantResponse:
    if plant_data.category_id is not None:
        is_category_exist = chk_category_exist(plant_data.category_id, session)
        if not is_category_exist:
            raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Category not found")

    plant = Plant.model_validate(plant_data)
    session.add(plant)
    session.commit()
    session.refresh(plant)
    return PlantResponse.model_validate(plant)


def update_plant(plant_id, plant_data: UpdatePlant, session: Session, curr: User):
    plant = session.get(Plant, plant_id)
    if not plant:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Plant not found")

    if plant_data.category_id is not None:
        is_category_exist = chk_category_exist(plant_data.category_id, session)
        if not is_category_exist:
            raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Category not found")

    updated_plant = plant_data.model_dump(exclude_unset=True)

    for key, value in updated_plant.items():
        setattr(plant, key, value)

    session.commit()
    session.refresh(plant)

    return PlantResponse.model_validate(plant)


def delete_plant(plant_id: int, session: Session):
    plant = session.get(Plant, plant_id)
    if not plant:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Plant not found")

    session.delete(plant)
    session.commit()
