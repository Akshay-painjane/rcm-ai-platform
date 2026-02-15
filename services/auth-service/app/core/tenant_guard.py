from fastapi import HTTPException, status

def enforce_tenant_access(
    token_payload: dict,
    tenant_id: str,
):
    if token_payload.get("tenant_id") != tenant_id:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Tenant access denied",
        )
