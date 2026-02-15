from fastapi import APIRouter, Depends
from app.core.dependencies import require_permission, get_current_user
from app.core.tenant_guard import enforce_tenant_access

router = APIRouter(prefix="/tenants", tags=["Tenants"])

@router.get(
    "/{tenant_id}/users",
    dependencies=[Depends(require_permission("user:view"))],
)
def list_users(
    tenant_id: str,
    user=Depends(get_current_user),
):
    enforce_tenant_access(user, tenant_id)

    return {"message": "Users for tenant"}

@router.delete(
    "/{tenant_id}/users/{user_id}",
    dependencies=[Depends(require_permission("user:delete"))],
)
def delete_user(
    tenant_id: str,
    user_id: str,
    user=Depends(get_current_user),
):
    enforce_tenant_access(user, tenant_id)

    return {"status": "deleted"}
