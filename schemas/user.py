from datetime import datetime, timezone

from pydantic import BaseModel, Field, EmailStr, ConfigDict

from enums.role import Role


class CreateUser(BaseModel):
    name: str = Field(min_length=3, max_length=100)
    email: EmailStr
    password: str
    role: Role = Field(default=Role.USER)
    nursery_id: int | None = None


class LoginUser(BaseModel):
    email: EmailStr
    password: str


class UserResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    name: str
    email: EmailStr
    role: Role
    nursery_id: int | None = None
    is_active: bool
    created_at: datetime
    updated_at: datetime | None = None


class Token(BaseModel):
    access_token: str
    refresh_token: str


class RefreshRequest(BaseModel):
    refresh_token: str
