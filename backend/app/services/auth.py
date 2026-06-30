# backend/app/services/auth.py
from datetime import datetime, timedelta
from jose import JWTError, jwt
from passlib.context import CryptContext
from sqlalchemy.orm import Session
import secrets
from app.config import settings
from app.models.user import User

pwd_context = CryptContext(schemes=['bcrypt'], deprecated='auto')

# Mots de passe 
def hash_password(password: str) -> str:
    return pwd_context.hash(password)

def verify_password(plain: str, hashed: str) -> bool:
    return pwd_context.verify(plain, hashed)

# JWT
def create_token(data: dict, expires_delta: timedelta) -> str:
    payload = data.copy()
    payload['exp'] = datetime.utcnow() + expires_delta
    return jwt.encode(
        payload, settings.secret_key,
        algorithm=settings.algorithm)                   

def create_access_token(user_id: int, role: str) -> str:
    return create_token(
        {'sub': str(user_id), 'role': role, 'type': 'access'},
        timedelta(minutes=settings.access_token_expire_minutes)
        )

def create_refresh_token(user_id: int) -> str:
    return create_token(
        {'sub': str(user_id), 'type': 'refresh'},
        timedelta(days=settings.refresh_token_expire_days)
        )

def decode_token(token: str) -> dict:
    return jwt.decode(
        token, settings.secret_key,
        algorithms=[settings.algorithm])

# UTILISATEURS
def get_user_by_email(db: Session, email: str) -> User | None:
    return db.query(User).filter(
        User.email == email).first()

def create_user(db, email, username, password) -> User:
    token = secrets.token_urlsafe(32)
    user = User(
        email = email,
        username = username,
        hashed_pwd = hash_password(password),
        validation_token = token,
        is_active = False,
        )
    db.add(user); db.commit(); db.refresh(user)
    return user



