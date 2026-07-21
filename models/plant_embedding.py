from sqlmodel import SQLModel, Field, Column
from pgvector.sqlalchemy import Vector


class PlantEmbedding(SQLModel, table=True):
    __tablename__ = "plant_embedding"

    id: int | None = Field(default=None, primary_key=True)
    plant_id: int = Field(foreign_key="plant.id", unique=True)
    content: str  # The text that was embedded
    embedding: list[float] = Field(sa_column=Column(Vector(384)))  # all-MiniLM-L6-v2 outputs 384 dims
