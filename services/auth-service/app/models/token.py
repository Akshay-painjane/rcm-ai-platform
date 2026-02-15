from sqlalchemy import Column, ForeignKey, Boolean, DateTime, String
from app.db.base import Base
from app.models.base import UUIDMixin

class RefreshToken(Base, UUIDMixin):
    __tablename__ = "refresh_tokens"

    user_id = Column(ForeignKey("users.id"), nullable=False)
    tenant_id = Column(ForeignKey("tenants.id"), nullable=False)
    token_hash = Column(String, nullable=False)
    expires_at = Column(DateTime, nullable=False)
    revoked = Column(Boolean, default=False)
