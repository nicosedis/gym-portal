# backend/app/models/booking.py
from sqlalchemy import ForeignKey, DateTime, Enum as SAEnum
from sqlalchemy.orm import Mapped, mapped_column, relationship
from datetime import datetime
import enum
from app.database import Base

class BookingStatus(str, enum.Enum):
    confirmed = 'confirmed'
    cancelled = 'cancelled'

class Booking(Base):
    __tablename__ = 'bookings'
    
    id : Mapped[int] = mapped_column(primary_key=True, index=True)
    user_id : Mapped[int] = mapped_column(ForeignKey('users.id'), nullable=False)
    room_id : Mapped[int] = mapped_column(ForeignKey('rooms.id'), nullable=False)
    start_dt : Mapped[datetime] = mapped_column(DateTime, nullable=False)
    end_dt : Mapped[datetime] = mapped_column(DateTime, nullable=False)
    status : Mapped[BookingStatus] = mapped_column(SAEnum(BookingStatus), default=BookingStatus.confirmed)
    created_at: Mapped[datetime] = mapped_column(default=datetime.utcnow)
    
    # Relations
    user : Mapped['User'] = relationship(back_populates='bookings')
    room : Mapped['Room'] = relationship(back_populates='bookings')
    