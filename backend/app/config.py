# backend/app/config.py
from pydantic_settings import BaseSettings
from functools import lru_cache
from pathlib import Path

# Chemin absolu vers backend/.env, calculé depuis l'emplacement de ce fichier
# (config.py est dans backend/app/, donc .env est un niveau au-dessus)
ENV_PATH = Path(__file__).resolve().parent.parent / ".env"
print(ENV_PATH)


class Settings(BaseSettings):
    # Champs sans valeur par défaut = OBLIGATOIRES
    # FastAPI refusera de démarrer s'ils sont absents du .env
    database_url: str
    secret_key: str
    # Champs avec valeur par défaut = optionnels
    algorithm: str = "HS256"
    access_token_expire_minutes: int = 30
    refresh_token_expire_days: int = 7
    app_name: str = "Gym Portal"
    environment: str = "development"
    account_validation_token_expire_hours: int = 24

    class Config:
        env_file = ENV_PATH  # env_file = ".env" # fichier à charger
        #env_file = "../.env" # fichier à charger
        env_file_encoding = "utf-8"

# lru_cache evite de relire le .env a chaque requete
@lru_cache()
def get_settings() -> Settings:
    return Settings()

settings = get_settings() # instance globale importable partout