# backend/app/main.py
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.config import settings
from app.routers import auth, rooms


app = FastAPI(
    title=settings.app_name,
    version="0.1.0",
    docs_url="/docs", # Swagger UI
    redoc_url="/redoc", # ReDoc
)

# CORS — autorise le frontend React a appeler l'API
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000"], # URL du frontend
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Enregistrement du router auth
app.include_router(auth.router, prefix='/auth', tags=['Authentification'])

app.include_router(rooms.router,prefix='/rooms', tags=['Salles'])


@app.get("/")
def root():
    return {"message": f"{settings.app_name} — API operationnelle"}

@app.get("/health")
def health():
    return {"status": "ok", "environment": settings.environment}


# Les routers seront ajoutes ici au fil des etapes :
# from app.routers import auth, rooms, bookings
# app.include_router(auth.router, prefix="/auth", tags=["Auth"])
# app.include_router(rooms.router, prefix="/rooms", tags=["Rooms"])