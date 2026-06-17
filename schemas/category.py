from datetime import datetime

from pydantic import BaseModel, Field, ConfigDict


# ── Request Schemas ──────────────────────────────────
class CreateCategory(BaseModel):
    name: str = Field(min_length=3, max_length=100)
    description: str | None = Field(default=None, min_length=3, max_length=500)
    is_active: bool = Field(default=True)


class UpdateCategory(BaseModel):
    name: str | None = Field(default=None, min_length=3, max_length=100)
    description: str | None = Field(default=None, min_length=3, max_length=500)
    is_active: bool | None = Field(default=None)


class AttachCategoryToPlant(BaseModel):
    plant_id: int
    category_id: int


# ── Response Schemas ──────────────────────────────────
class CategoryResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    name: str
    description: str | None = None
    is_active: bool
    created_at: datetime
    updated_at: datetime | None = None
