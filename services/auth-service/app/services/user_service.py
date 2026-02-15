from sqlalchemy.orm import Session
from app.models.user import User, AuthProvider
from app.utils.hashing import hash_password

def create_user(
    db: Session,
    email: str,
    password: str,
) -> User:
    user = User(
        email=email,
        password_hash=hash_password(password),
        auth_provider=AuthProvider.local,
        is_verified=False,
    )
    db.add(user)
    db.commit()
    db.refresh(user)
    return user


def get_user_by_email(db: Session, email: str) -> User | None:
    return db.query(User).filter(User.email == email).first()


from app.models.user import User, AuthProvider

def get_or_create_google_user(db, email: str) -> User:
    user = db.query(User).filter(User.email == email).first()
    if user:
        return user

    user = User(
        email=email,
        auth_provider=AuthProvider.google,
        is_verified=True,
    )
    db.add(user)
    db.commit()
    db.refresh(user)
    return user
