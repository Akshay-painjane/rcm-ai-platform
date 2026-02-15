from sqlalchemy.orm import Session
from app.models.tenant import Tenant

def create_tenant(db: Session, name: str, slug: str) -> Tenant:
    tenant = Tenant(name=name, slug=slug)
    db.add(tenant)
    db.commit()
    db.refresh(tenant)
    return tenant
