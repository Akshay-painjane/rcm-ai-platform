from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from app.schemas.auth import GoogleAuthRequest
from app.services.oauth_service import (
    exchange_code_for_token,
    fetch_google_user,
)
from app.schemas.auth import RegisterRequest, LoginRequest
from app.schemas.token import TokenResponse
from app.db.session import SessionLocal
from app.services.user_service import create_user, get_user_by_email,get_or_create_google_user
from app.services.tenant_service import create_tenant
from app.services.auth_service import (
    bootstrap_admin_role,
    assign_role,
    create_refresh_token,
    authenticate_user,
)
from app.core.security import create_user_access_token
from app.models.user_tenant import UserTenant
router = APIRouter(prefix="/auth", tags=["Auth"])

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


@router.post("/register", response_model=TokenResponse)
def register(payload: RegisterRequest, db: Session = Depends(get_db)):
    if get_user_by_email(db, payload.email):
        raise HTTPException(status_code=400, detail="Email already exists")

    tenant = create_tenant(db, payload.tenant_name, payload.tenant_slug)
    user = create_user(db, payload.email, payload.password)

    db.add(
        UserTenant(
            user_id=user.id,
            tenant_id=tenant.id,
            is_owner=True,
        )
    )
    db.commit()

    admin_role = bootstrap_admin_role(db, tenant.id)
    assign_role(db, user.id, tenant.id, admin_role.id)

    access_token = create_user_access_token(
        user=user,
        tenant_id=tenant.id,
        roles=[admin_role],
    )
    refresh_token = create_refresh_token(db, user.id, tenant.id)

    return TokenResponse(
        access_token=access_token,
        refresh_token=refresh_token,
    )


@router.post("/login", response_model=TokenResponse)
def login(payload: LoginRequest, db: Session = Depends(get_db)):
    user = get_user_by_email(db, payload.email)
    if not user:
        raise HTTPException(status_code=401, detail="Invalid credentials")

    authenticate_user(db, user, payload.password)

    user_tenant = user.user_tenants[0]  # default tenant
    roles = user.roles_for_tenant(user_tenant.tenant_id)

    access_token = create_user_access_token(
        user=user,
        tenant_id=user_tenant.tenant_id,
        roles=roles,
    )
    refresh_token = create_refresh_token(db, user.id, user_tenant.tenant_id)

    return TokenResponse(
        access_token=access_token,
        refresh_token=refresh_token,
    )


@router.post("/google", response_model=TokenResponse)
def google_auth(payload: GoogleAuthRequest, db: Session = Depends(get_db)):
    access_token = exchange_code_for_token(payload.code)
    google_user = fetch_google_user(access_token)

    email = google_user["email"]

    user = get_or_create_google_user(db, email)

    if not user.user_tenants:
        tenant = create_tenant(
            db,
            name=f"{email.split('@')[0]}'s Org",
            slug=email.split("@")[0],
        )
        db.add(
            UserTenant(
                user_id=user.id,
                tenant_id=tenant.id,
                is_owner=True,
            )
        )
        db.commit()

        admin_role = bootstrap_admin_role(db, tenant.id)
        assign_role(db, user.id, tenant.id, admin_role.id)
        roles = [admin_role]
    else:
        tenant = user.user_tenants[0].tenant
        roles = user.roles_for_tenant(tenant.id)

    jwt_token = create_user_access_token(
        user=user,
        tenant_id=tenant.id,
        roles=roles,
    )

    refresh_token = create_refresh_token(db, user.id, tenant.id)

    return TokenResponse(
        access_token=jwt_token,
        refresh_token=refresh_token,
    )
