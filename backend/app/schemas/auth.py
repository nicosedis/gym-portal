# backend/app/schemas/auth.py
from pydantic import BaseModel, EmailStr, field_validator
from app.models.user import UserRole

class UserCreate(BaseModel):
    """Données attendues lors de l'inscription."""
    email : EmailStr
    username : str
    password : str
    
    @field_validator('password')
    @classmethod
    def password_strength(cls, v):
        if len(v) < 8:
            raise ValueError('Minimum 8 caractères')
        return v

    @field_validator('username')
    @classmethod
    def username_alphanum(cls, v):
        if not v.replace('_',''). replace('-','').isalnum():
            raise ValueError('username : lettres, chiffres, _ et - uniquement')
        return v.lower()

class UserLogin(BaseModel):
    """Données attendues lors du login."""
    email : EmailStr
    password : str

class Token(BaseModel):
    """Réponse du login."""
    access_token : str
    refresh_token : str
    token_type : str = 'bearer'

class UserOut(BaseModel):
    """Données utilisateur renvoyées par l'API (sans hashed_pwd)."""
    id : int
    email : str
    username : str
    role : UserRole
    is_active : bool
    model_config = {'from_attributes': True} # SQLAlchemy → Pydantic

