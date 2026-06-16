from datetime import datetime, timezone
from enum import Enum
from typing import Optional
from sqlmodel import SQLModel, Field


class DifficultyLevel(str, Enum):
    EASY = "Easy"
    MEDIUM = "Medium"
    HARD = "Hard"


class Plant(SQLModel, table=True):
    # ── Basic Info ────────────────────────────────────────
    id: Optional[int] = Field(default=None, primary_key=True)
    name: str = Field(min_length=3, max_length=100)
    description: Optional[str] = Field(default=None, min_length=3, max_length=500)
    scientific_name: Optional[str] = Field(default=None, min_length=3, max_length=100)
    category_id: Optional[int] = Field(default=None, foreign_key="category.id")

    # ── Pricing & Stock ───────────────────────────────────
    price: float = Field(gt=0)
    stock_quantity: int = Field(ge=0)
    low_stock_threshold: int = Field(ge=0, default=5)

    # ── Plant Details ─────────────────────────────────────
    difficulty_level: DifficultyLevel = Field(default=DifficultyLevel.EASY)
    is_indoor: bool = Field(default=False)
    is_available: bool = Field(default=True)
    image_url: Optional[str] = Field(default=None)

    # ── Timestamps ────────────────────────────────────────
    created_at: datetime = Field(default_factory=lambda: datetime.now(timezone.utc))
    updated_at: Optional[datetime] = Field(default=None)


class Category(SQLModel, table=True):
    id: Optional[int] = Field(default=None, primary_key=True)
    name: str = Field(min_length=3, max_length=100)
    description: Optional[str] = Field(default=None, min_length=3, max_length=500)
    is_active: bool = Field(default=True)
    created_at: datetime = Field(default_factory=lambda: datetime.now(timezone.utc))
    updated_at: Optional[datetime] = Field(default=None)


# ── Request Model ──────────────────────────────────

class CreatePlant(SQLModel):
    name: str = Field(min_length=3, max_length=100)
    description: Optional[str] = Field(default=None, min_length=3, max_length=500)
    scientific_name: Optional[str] = Field(default=None, min_length=3, max_length=100)
    category_id: Optional[int] = Field(default=None)

    price: float = Field(gt=0)
    stock_quantity: int = Field(ge=0)
    low_stock_threshold: int = Field(ge=0, default=5)

    difficulty_level: DifficultyLevel = Field(default=DifficultyLevel.EASY)
    is_indoor: bool = Field(default=False)
    is_available: bool = Field(default=True)
    image_url: Optional[str] = Field(default=None)


class CreateCategoryPlant(SQLModel):
    name: str = Field(min_length=3, max_length=100)
    description: Optional[str] = Field(default=None, min_length=3, max_length=500)
    is_active: bool = Field(default=True)


class PlantResponse(SQLModel):
    id: int
    name: str
    description: Optional[str] = None
    scientific_name: Optional[str] = None
    category_id: Optional[int] = None
    price: float
    stock_quantity: int
    low_stock_threshold: int
    difficulty_level: DifficultyLevel
    is_indoor: bool
    is_available: bool
    image_url: Optional[str] = None
    created_at: datetime
    updated_at: Optional[datetime] = None


class CategoryResponse(SQLModel):
    id: int
    name: str
    description: Optional[str] = None
    is_active: bool
    created_at: datetime
    updated_at: Optional[datetime] = None


class AttachCategoryToPlant(SQLModel):
    plant_id: int
    category_id: int
