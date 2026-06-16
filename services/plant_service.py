from datetime import datetime, timezone

from fastapi import HTTPException, status
from sqlmodel import Session, select

from schemas.plant import CreatePlant, PlantResponse, UpdatePlant
from schemas.category import CreateCategory, CategoryResponse, AttachCategoryToPlant, UpdateCategory
from models.plant import Plant, Category
from repositories.category_repository import chk_category_exist


def get_all_plants(session: Session) -> list[PlantResponse]:
    plants = session.exec(select(Plant)).all()
    return [PlantResponse.model_validate(plant) for plant in plants]


def get_plant_by_id(plant_id: int, session: Session) -> PlantResponse:
    plant = session.get(Plant, plant_id)
    if not plant:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Plant not found")
    return PlantResponse.model_validate(plant)


def create_plant(plant_data: CreatePlant, session: Session) -> PlantResponse:
    if plant_data.category_id is not None:
        is_category_exist = chk_category_exist(plant_data.category_id, session)
        if not is_category_exist:
            raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Category not found")

    plant = Plant.model_validate(plant_data)
    session.add(plant)
    session.commit()
    session.refresh(plant)
    return PlantResponse.model_validate(plant)


def update_plant(plant_id, plant_data: UpdatePlant, session: Session):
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


def get_all_categories(session: Session) -> list[CategoryResponse]:
    all_categories = session.exec(select(Category)).all()
    return [CategoryResponse.model_validate(category) for category in all_categories]


def get_category_by_id(category_id: int, session: Session) -> CategoryResponse:
    category = session.get(Category, category_id)
    if not category:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Category not found")

    return CategoryResponse.model_validate(category)


def create_category(category_data: CreateCategory, session: Session) -> CategoryResponse:
    category = Category.model_validate(category_data)
    session.add(category)
    session.commit()
    session.refresh(category)
    return CategoryResponse.model_validate(category)


def update_category(category_id: int, category_data: UpdateCategory, session: Session):
    category = session.get(Category, category_id)
    if not category:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Category not found")

    if not category.is_active:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail="Category is inactive")

    updated_category = category_data.model_dump(exclude_unset=True)

    for key, value in updated_category.items():
        setattr(category, key, value)

    session.commit()
    session.refresh(category)
    return CategoryResponse.model_validate(category)


def delete_category(category_id: int, session: Session):
    category = session.get(Category, category_id)
    if not category:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Category not found")

    session.delete(category)
    session.commit()


def attach_category_to_plant(attach_category_to_plant_data: AttachCategoryToPlant, session: Session):
    plant_id = attach_category_to_plant_data.plant_id
    category_id = attach_category_to_plant_data.category_id

    # Validate plant exists
    plant = session.exec(select(Plant).where(Plant.id == plant_id)).first()
    if not plant:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Plant not found")

    # Validate category exists
    category = session.exec(select(Category).where(Category.id == category_id)).first()
    if not category:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Category not found")

    # Update the category_id on the plant
    plant.category_id = category_id
    plant.updated_at = datetime.now(timezone.utc)

    session.commit()
    session.refresh(plant)

    return plant
