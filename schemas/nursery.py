from datetime import datetime

from pydantic import BaseModel, Field, EmailStr, ConfigDict


class CreateNursery(BaseModel):
    name: str = Field(min_length=3, max_length=100)
    email: EmailStr


class NurseryResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    name: str
    email: EmailStr
    is_active: bool
    created_at: datetime
    updated_at: datetime | None = None
