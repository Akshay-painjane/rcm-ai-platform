from pydantic import BaseModel
from uuid import UUID
from typing import List

class RoleCreate(BaseModel):
    name: str

class RoleResponse(BaseModel):
    id: UUID
    name: str
    permissions: List[str] = []

    class Config:
        from_attributes = True
