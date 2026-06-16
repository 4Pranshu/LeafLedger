from datetime import datetime, timezone
from typing import Optional
from pydantic import EmailStr

from sqlmodel import SQLModel, Field
from enums.role import Role


class User(SQLModel, table=True):
    id: Optional[int] = Field(default=None, primary_key=True)
    name: str = Field(min_length=3, max_length=100)
    email: EmailStr = Field(unique=True, index=True)
    hashed_password: str
    role: Role = Field(default=Role.USER)
    nursery_id: Optional[int] = Field(default=None, foreign_key="nursery.id")
    is_active: bool = Field(default=True)
    created_at: datetime = Field(default_factory=lambda: datetime.now(timezone.utc))
    updated_at: Optional[datetime] = Field(default=None)
