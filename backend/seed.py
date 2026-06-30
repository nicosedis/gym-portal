# backend/seed.py — à lancer UNE seule fois
from app.database import SessionLocal
from app.models.user import User, UserRole
from passlib.context import CryptContext

pwd_context = CryptContext(schemes=['bcrypt'], deprecated='auto')

def seed():
    db = SessionLocal()
    try:
        existing = db.query(User).filter(User.email == 'admin@gymportal.fr').first()
        if existing:
            print('Admin déjà présent'); return
        admin = User(
        email = 'admin@gymportal.fr',
        username = 'admin',
        hashed_pwd = pwd_context.hash('Admin1234!'),
        role = UserRole.admin,
        is_active = True, # pas besoin de validation pour le seed
        )
        db.add(admin)
        db.commit()
        print('Admin créé : admin@gymportal.fr / Admin1234!')
    finally:
        db.close()
if __name__ == '__main__':
    seed()

