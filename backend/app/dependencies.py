from fastapi import Depends, HTTPException, status
from fastapi.security import OAuth2PasswordBearer
from jose import JWTError
from sqlalchemy.orm import Session
from app.database import get_db
from app.models.user import User, UserRole
from app.services.auth import decode_token

#oauth2_scheme = OAuth2PasswordBearer(tokenUrl='/auth/login')
oauth2_scheme = OAuth2PasswordBearer(tokenUrl="/auth/token")

def get_current_user(
    token: str = Depends(oauth2_scheme),
        db: Session = Depends(get_db)
        ) -> User:
        credentials_exc = HTTPException(
        status_code=status.HTTP_401_UNAUTHORIZED,
        detail='Token invalide ou expiré',
        headers={'WWW-Authenticate': 'Bearer'},
        )
        try:
            payload = decode_token(token)
            user_id = int(payload.get('sub'))
            if payload.get('type') != 'access':
                raise credentials_exc
        except (JWTError, TypeError, ValueError):
            raise credentials_exc
        
        user = db.get(User, user_id)
        if user is None or not user.is_active:
            raise credentials_exc
        return user


def get_active_user(current_user: User = Depends(get_current_user)) -> User:
    """Alias explicite — utilisateur connecté et actif."""
    return current_user

def require_admin(current_user: User = Depends(get_current_user)) -> User:
    """Lève 403 si l'utilisateur n'est pas admin."""
    if current_user.role != UserRole.admin:
        raise HTTPException(status.HTTP_403_FORBIDDEN, 'Accès réservé aux admins')
    return current_user