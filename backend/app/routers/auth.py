# backend/app/routers/auth.py
from fastapi import APIRouter, Depends, HTTPException, status
from fastapi.security import OAuth2PasswordRequestForm
from sqlalchemy.orm import Session
from app.database import get_db
from app.schemas.auth import UserCreate, UserLogin, Token, UserOut
from app.services import auth as auth_svc
from app.dependencies import get_current_user
from app.models.user import User
router = APIRouter()

# ■■ Inscription ■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■
@router.post('/register', status_code=status.HTTP_201_CREATED)
def register(body: UserCreate, db: Session = Depends(get_db)):
    if auth_svc.get_user_by_email(db, body.email):
        raise HTTPException(status.HTTP_409_CONFLICT,
            'Email deja utilise')
    user = auth_svc.create_user(
        db, body.email, body.username, body.password)
    return {'message': 'Compte cree.',
    'validation_token': user.validation_token}

# ■■ Validation du compte ■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■
@router.get('/verify/{token}')
def verify_account(token: str, db: Session = Depends(get_db)):
    user = db.query(User).filter(
        User.validation_token == token).first()
    if not user:
        raise HTTPException(status.HTTP_404_NOT_FOUND,
            'Token invalide')
    user.is_active = True
    user.validation_token = None
    db.commit()
    return {'message': 'Compte valide.'}

# ■■ Login ■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■
@router.post('/login', response_model=Token)
def login(body: UserLogin, db: Session = Depends(get_db)):
    user = auth_svc.get_user_by_email(db, body.email)
    if not user or not auth_svc.verify_password(
        body.password, user.hashed_pwd):
            raise HTTPException(status.HTTP_401_UNAUTHORIZED,
                'Identifiants incorrects')
    if not user.is_active:
        raise HTTPException(status.HTTP_403_FORBIDDEN,
            'Compte non valide')
    return Token(
        access_token = auth_svc.create_access_token(
            user.id, user.role),
        refresh_token = auth_svc.create_refresh_token(user.id)
    )

@router.post("/token", response_model=Token)
def login_form(
    form_data: OAuth2PasswordRequestForm = Depends(),
    db: Session = Depends(get_db)
):
    """Endpoint OAuth2 form-data — utilisé par Swagger UI."""
    user = auth_svc.get_user_by_email(db, form_data.username)
    if not user or not auth_svc.verify_password(form_data.password, user.hashed_pwd):
        raise HTTPException(status.HTTP_401_UNAUTHORIZED, "Identifiants incorrects")
    if not user.is_active:
        raise HTTPException(status.HTTP_403_FORBIDDEN, "Compte non validé")
    return Token(
        access_token  = auth_svc.create_access_token(user.id, user.role),
        refresh_token = auth_svc.create_refresh_token(user.id)
    )

# ■■ Profil courant ■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■
@router.get('/me', response_model=UserOut)
def me(current_user: User = Depends(get_current_user)):
    return current_user
