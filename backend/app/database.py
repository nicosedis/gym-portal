# backend/app/database.py
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, DeclarativeBase
from app.config import settings

engine = create_engine(
    settings.database_url,
    pool_pre_ping=True, # verifie la connexion avant usage
    echo=settings.environment == "development", # log SQL en dev
)

SessionLocal = sessionmaker(
    autocommit=False,
    autoflush=False,
    bind=engine
)

class Base(DeclarativeBase):
    pass

def get_db():
    """Dependance FastAPI — fournit une session DB et la ferme apres la requete."""
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close() # toujours execute, meme en cas d'exception

