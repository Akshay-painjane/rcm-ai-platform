from sqlalchemy.orm import relationship
from app.db.base import Base
from app.models.base import UUIDMixin, TimestampMixin
from sqlalchemy import Column, ForeignKey, Boolean

class UserTenant(Base, UUIDMixin, TimestampMixin):
    __tablename__ = "user_tenants"

    user_id = Column(ForeignKey("users.id"), nullable=False)
    tenant_id = Column(ForeignKey("tenants.id"), nullable=False)
    is_owner = Column(Boolean, default=False)

    user = relationship("User", back_populates="user_tenants")
    tenant = relationship("Tenant")
