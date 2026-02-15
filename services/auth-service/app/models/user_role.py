from sqlalchemy.orm import relationship
from app.db.base import Base
from sqlalchemy import Column, ForeignKey

class UserRole(Base):
    __tablename__ = "user_roles"

    user_id = Column(ForeignKey("users.id"), primary_key=True)
    role_id = Column(ForeignKey("roles.id"), primary_key=True)
    tenant_id = Column(ForeignKey("tenants.id"), primary_key=True)

    user = relationship("User", back_populates="user_roles")
    role = relationship("Role")
