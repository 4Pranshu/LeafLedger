from sqlmodel import Session, select
from models.plants import Plant, CreatePlant, PlantResponse, CreateCategoryPlant, Category, CategoryResponse


def get_all_plants(session: Session) -> list[PlantResponse]:
    plants = session.exec(select(Plant)).all()
    return [PlantResponse.model_validate(plant) for plant in plants]


def create_plant(plant_data: CreatePlant, session: Session) -> PlantResponse:
    plant = Plant.model_validate(plant_data)
    session.add(plant)
    session.commit()
    session.refresh(plant)
    return PlantResponse.model_validate(plant)


def create_category(category_data: CreateCategoryPlant, session: Session) -> CategoryResponse:
    category = Category.model_validate(category_data)
    session.add(category)
    session.commit()
    session.refresh(category)
    return CategoryResponse.model_validate(category)


def get_all_categories(session: Session) -> list[CategoryResponse]:
    all_categories = session.exec(select(Category)).all()
    return [CategoryResponse.model_validate(category) for category in all_categories]
