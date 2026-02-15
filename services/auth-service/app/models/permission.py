from sqlalchemy.orm import relationship
from app.db.base import Base
from app.models.base import UUIDMixin
from sqlalchemy import Column, String, Text

class Permission(Base, UUIDMixin):
    __tablename__ = "permissions"

    name = Column(String(150), unique=True, nullable=False)
    description = Column(Text)
