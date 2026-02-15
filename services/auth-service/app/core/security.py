from typing import List
from uuid import UUID

from fastapi import HTTPException, status
from app.utils.tokens import create_access_token
from app.models.user import User
from app.models.role import Role


def build_token_payload(
    *,
    user: User,
    tenant_id: UUID,
    roles: List[Role],
) -> dict:
    """
    Build JWT payload with tenant + RBAC info
    """
    permissions = set()

    for role in roles:
        for perm in role.permissions:
            permissions.add(perm.name)

    return {
        "sub": str(user.id),
        "email": user.email,
        "tenant_id": str(tenant_id),
        "roles": [role.name for role in roles],
        "permissions": list(permissions),
    }


def create_user_access_token(
    *,
    user: User,
    tenant_id: UUID,
    roles: List[Role],
) -> str:
    payload = build_token_payload(
        user=user,
        tenant_id=tenant_id,
        roles=roles,
    )
    return create_access_token(payload)



def require_permission(permission: str):
    def checker(token_payload: dict):
        if permission not in token_payload.get("permissions", []):
            raise HTTPException(
                status_code=status.HTTP_403_FORBIDDEN,
                detail="Insufficient permissions",
            )
    return checker


def require_tenant(tenant_id: str, token_payload: dict):
    if token_payload.get("tenant_id") != tenant_id:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Tenant access denied",
        )
