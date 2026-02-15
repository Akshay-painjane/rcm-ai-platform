from pydantic import BaseModel, Field
from uuid import UUID

class TenantCreate(BaseModel):
    name: str = Field(..., min_length=2)
    slug: str = Field(..., min_length=2)

class TenantResponse(BaseModel):
    id: UUID
    name: str
    slug: str
    is_active: bool

    class Config:
        from_attributes = True
