# backend/app/models/room.py
from sqlalchemy import String, Integer, Boolean
from sqlalchemy.orm import Mapped, mapped_column, relationship
from app.database import Base

class Room(Base):
    __tablename__ = 'rooms'

    id : Mapped[int] = mapped_column(primary_key=True, index=True)
    name : Mapped[str] = mapped_column(String(100), nullable=False)
    description : Mapped[str | None] = mapped_column(String(500), nullable=True)
    capacity : Mapped[int] = mapped_column(Integer, nullable=False) # personnes max
    is_active : Mapped[bool] = mapped_column(Boolean, default=True)
    
    # Relations
    bookings : Mapped[list['Booking']] = relationship(back_populates='room')
    unavailabilities: Mapped[list['RoomUnavailability']] = relationship(back_populates='room')

