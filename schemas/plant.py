from datetime import datetime

from pydantic import BaseModel, Field, field_validator, model_validator, ConfigDict

from enums.plant import DifficultyLevel


# ── Request Schemas ──────────────────────────────────

class CreatePlant(BaseModel):
    name: str = Field(min_length=3, max_length=100)
    description: str | None = Field(default=None, min_length=3, max_length=500)
    scientific_name: str | None = Field(default=None, min_length=3, max_length=100)
    category_id: int | None = Field(default=None)

    price: float = Field(gt=0)
    stock_quantity: int = Field(ge=0)
    low_stock_threshold: int = Field(ge=0, default=5)

    difficulty_level: DifficultyLevel = Field(default=DifficultyLevel.EASY)
    is_indoor: bool = Field(default=False)
    is_available: bool = Field(default=True)
    image_url: str | None = Field(default=None)


class UpdatePlant(BaseModel):
    name: str | None = Field(default=None, min_length=3, max_length=100)
    description: str | None = Field(default=None, min_length=3, max_length=500)
    scientific_name: str | None = Field(default=None, min_length=3, max_length=100)
    category_id: int | None = Field(default=None)
    price: float | None = Field(default=None, gt=0)
    stock_quantity: int | None = Field(default=None, ge=0)
    low_stock_threshold: int | None = Field(default=None, ge=0)
    difficulty_level: DifficultyLevel | None = Field(default=None)
    is_indoor: bool | None = Field(default=None)
    is_available: bool | None = Field(default=None)
    image_url: str | None = Field(default=None)

    @field_validator("name", "description", "scientific_name", "image_url", mode="before")
    @classmethod
    def not_blank(cls, v: str) -> str | None:
        if v is not None and not v.strip():
            raise ValueError("Field cannot be blank or whitespace")
        return v.strip() if v else v

    @model_validator(mode="after")
    def at_least_one_field_updated(self):
        fields = [
            self.name, self.description, self.scientific_name,
            self.category_id, self.price, self.stock_quantity,
            self.low_stock_threshold, self.difficulty_level,
            self.is_indoor, self.is_available, self.image_url
        ]
        if all(v is None for v in fields):
            raise ValueError("At least one field must be provided for update")
        return self


# ── Response Schemas ──────────────────────────────────

class PlantResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    name: str
    description: str | None = None
    scientific_name: str | None = None
    category_id: int | None = None
    price: float
    stock_quantity: int
    low_stock_threshold: int
    difficulty_level: DifficultyLevel
    is_indoor: bool
    is_available: bool
    image_url: str | None = None
    created_at: datetime
    updated_at: datetime | None = None
