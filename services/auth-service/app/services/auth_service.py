from sqlalchemy.orm import Session
from fastapi import HTTPException, status
from datetime import datetime, timedelta
import uuid

from app.models.user_tenant import UserTenant
from app.models.role import Role
from app.models.user_role import UserRole
from app.models.token import RefreshToken
from app.core.security import create_user_access_token
from app.utils.hashing import verify_password
from app.core.config import settings

def bootstrap_admin_role(db: Session, tenant_id):
    role = Role(name="ADMIN", tenant_id=tenant_id)
    db.add(role)
    db.commit()
    db.refresh(role)
    return role


def assign_role(db: Session, user_id, tenant_id, role_id):
    db.add(
        UserRole(
            user_id=user_id,
            tenant_id=tenant_id,
            role_id=role_id,
        )
    )
    db.commit()


def create_refresh_token(db: Session, user_id, tenant_id):
    token = uuid.uuid4().hex
    refresh = RefreshToken(
        user_id=user_id,
        tenant_id=tenant_id,
        token_hash=token,
        expires_at=datetime.utcnow() + timedelta(days=7),
    )
    db.add(refresh)
    db.commit()
    return token


def authenticate_user(db: Session, user, password: str):
    if not verify_password(password, user.password_hash):
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Invalid credentials",
        )
