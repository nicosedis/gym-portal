# backend/app/schemas/room.py
from pydantic import BaseModel, Field
from datetime import datetime

# ■■ Salle ■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■
class RoomCreate(BaseModel):
    name : str = Field(min_length=2, max_length=100)
    description : str | None = None
    capacity : int = Field(gt=0, le=200)


class RoomUpdate(BaseModel):
    name : str | None = Field(None, min_length=2, max_length=100)
    description : str | None = None
    capacity : int | None = Field(None, gt=0, le=200)
    is_active : bool | None = None


class RoomOut(BaseModel):
    id : int
    name : str
    description : str | None
    capacity : int
    is_active : bool

    model_config = {'from_attributes': True}

# ■■ Indisponibilité ■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■
class UnavailabilityCreate(BaseModel):
    start_dt : datetime
    end_dt : datetime
    reason : str | None = None

class UnavailabilityOut(BaseModel):
    id : int
    room_id : int
    start_dt : datetime
    end_dt : datetime
    reason : str | None
    
    model_config = {'from_attributes': True}