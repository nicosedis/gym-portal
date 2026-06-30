# backend/app/models/user.py
from sqlalchemy import String, Boolean, Enum as SAEnum
from sqlalchemy.orm import Mapped, mapped_column, relationship
from datetime import datetime
import enum
from app.database import Base

class UserRole(str, enum.Enum):
    user = 'user'
    admin = 'admin'

class User(Base):
    __tablename__ = 'users'
    id : Mapped[int] = mapped_column(primary_key=True, index=True)
    email : Mapped[str] = mapped_column(String(255), unique=True, index=True, nullable=False)
    username : Mapped[str] = mapped_column(String(100), unique=True, index=True, nullable=False)
    hashed_pwd : Mapped[str] = mapped_column(String(255), nullable=False)
    role : Mapped[UserRole] = mapped_column(SAEnum(UserRole), default=UserRole.user)
    is_active : Mapped[bool] = mapped_column(Boolean, default=False) # False avant validation

    # Token de validation de compte (None = déjà validé)
    validation_token : Mapped[str | None] = mapped_column(String(255), nullable=True)
    created_at : Mapped[datetime] = mapped_column(default=datetime.utcnow)

    # Relations
    bookings : Mapped[list['Booking']] = relationship(back_populates='user') 



