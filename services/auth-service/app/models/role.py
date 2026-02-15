from sqlalchemy.orm import relationship
from app.db.base import Base
from app.models.base import UUIDMixin, TimestampMixin
from sqlalchemy import Column, String, ForeignKey

class Role(Base, UUIDMixin, TimestampMixin):
    __tablename__ = "roles"

    tenant_id = Column(ForeignKey("tenants.id"), nullable=False)
    name = Column(String(100), nullable=False)

    permissions = relationship(
        "Permission",
        secondary="role_permissions",
        lazy="selectin",
    )
