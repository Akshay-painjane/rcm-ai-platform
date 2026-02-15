from sqlalchemy.orm import relationship
from app.db.base import Base
from app.models.base import UUIDMixin, TimestampMixin
from sqlalchemy import Column, String, Boolean, Enum
import enum

class AuthProvider(str, enum.Enum):
    local = "local"
    google = "google"

class User(Base, UUIDMixin, TimestampMixin):
    __tablename__ = "users"

    email = Column(String(255), unique=True, index=True, nullable=False)
    password_hash = Column(String, nullable=True)
    is_active = Column(Boolean, default=True)
    is_verified = Column(Boolean, default=False)
    auth_provider = Column(Enum(AuthProvider), nullable=False)

    user_tenants = relationship(
        "UserTenant",
        back_populates="user",
        lazy="selectin",
    )

    user_roles = relationship(
        "UserRole",
        back_populates="user",
        lazy="selectin",
    )

    def roles_for_tenant(self, tenant_id):
        return [
            ur.role
            for ur in self.user_roles
            if ur.tenant_id == tenant_id
        ]
