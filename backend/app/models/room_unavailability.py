# backend/app/models/room_unavailability.py
from sqlalchemy import ForeignKey, DateTime, String
from sqlalchemy.orm import Mapped, mapped_column, relationship
from datetime import datetime
from app.database import Base

class RoomUnavailability(Base):
    __tablename__ = 'room_unavailabilities'

    id : Mapped[int] = mapped_column(primary_key=True, index=True)
    room_id : Mapped[int] = mapped_column(ForeignKey('rooms.id'), nullable=False)
    start_dt : Mapped[datetime] = mapped_column(DateTime, nullable=False)
    end_dt : Mapped[datetime] = mapped_column(DateTime, nullable=False)
    reason : Mapped[str | None] = mapped_column(String(255), nullable=True)
    
    # Relation
    room : Mapped['Room'] = relationship(back_populates='unavailabilities')