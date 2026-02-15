from pydantic import BaseModel, EmailStr
from uuid import UUID

class UserBase(BaseModel):
    email: EmailStr
    is_active: bool

class UserCreate(BaseModel):
    email: EmailStr
    password: str

class UserUpdate(BaseModel):
    is_active: bool | None = None

class UserResponse(UserBase):
    id: UUID
    is_verified: bool
    auth_provider: str

    class Config:
        from_attributes = True
