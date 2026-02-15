from sqlalchemy import Column, ForeignKey
from app.db.base import Base

class RolePermission(Base):
    __tablename__ = "role_permissions"

    role_id = Column(ForeignKey("roles.id"), primary_key=True)
    permission_id = Column(ForeignKey("permissions.id"), primary_key=True)
