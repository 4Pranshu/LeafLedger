from datetime import datetime, timezone

from sqlmodel import SQLModel, Field

from enums.plant import DifficultyLevel


class Plant(SQLModel, table=True):
    # ── Basic Info ────────────────────────────────────────
    id: int | None = Field(default=None, primary_key=True)
    name: str = Field(min_length=3, max_length=100)
    description: str | None = Field(default=None, min_length=3, max_length=500)
    scientific_name: str | None = Field(default=None, min_length=3, max_length=100)
    category_id: int | None = Field(default=None, foreign_key="category.id")

    # ── Pricing & Stock ───────────────────────────────────
    price: float = Field(gt=0)
    stock_quantity: int = Field(ge=0)
    low_stock_threshold: int = Field(ge=0, default=5)

    # ── Plant Details ─────────────────────────────────────
    difficulty_level: DifficultyLevel = Field(default=DifficultyLevel.EASY)
    is_indoor: bool = Field(default=False)
    is_available: bool = Field(default=True)
    image_url: str | None = Field(default=None)

    # ── Timestamps ────────────────────────────────────────
    created_at: datetime = Field(default_factory=lambda: datetime.now(timezone.utc))
    updated_at: datetime | None = Field(default=None)


class Category(SQLModel, table=True):
    id: int | None = Field(default=None, primary_key=True)
    name: str = Field(min_length=3, max_length=100)
    description: str | None = Field(default=None, min_length=3, max_length=500)
    is_active: bool = Field(default=True)
    created_at: datetime = Field(default_factory=lambda: datetime.now(timezone.utc))
    updated_at: datetime | None = Field(default=None)
