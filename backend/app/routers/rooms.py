# backend/app/routers/rooms.py
from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from typing import List
from app.database import get_db
from app.models.room import Room
from app.models.room_unavailability import RoomUnavailability
from app.schemas.room import (
    RoomCreate, RoomUpdate, RoomOut,
    UnavailabilityCreate, UnavailabilityOut
    )
from app.dependencies import require_admin

router = APIRouter()

# ■■ Créer une salle ■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■
@router.post('/', response_model=RoomOut,
status_code=status.HTTP_201_CREATED)
def create_room(body: RoomCreate, db : Session = Depends(get_db), _ = Depends(require_admin)):
    room = Room(**body.model_dump())
    db.add(room)
    db.commit()
    db.refresh(room)
    return room

# ■■ Lister toutes les salles ■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■
@router.get('/', response_model=List[RoomOut])
def list_rooms(db: Session = Depends(get_db)):
    # Accessible à tous (même non connecté)
    return db.query(Room).filter(Room.is_active == True).all()


# ■■ Détail d'une salle ■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■
@router.get('/{room_id}', response_model=RoomOut)
def get_room(room_id: int, db: Session = Depends(get_db)):
    room = db.get(Room, room_id)
    if not room:
        raise HTTPException(status.HTTP_404_NOT_FOUND,
            'Salle introuvable')
    return room


# ■■ Modifier une salle (admin) ■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■
@router.put('/{room_id}', response_model=RoomOut)
def update_room(room_id: int,body : RoomUpdate,db : Session = Depends(get_db),_ = Depends(require_admin)):
    room = db.get(Room, room_id)
    if not room:
        raise HTTPException(status.HTTP_404_NOT_FOUND,
            'Salle introuvable')
    for field, value in body.model_dump(exclude_unset=True).items():
        setattr(room, field, value)
    db.commit()
    db.refresh(room)
    return room

# ■■ Désactiver une salle (soft delete) ■■■■■■■■■■■■■■■■■■■■■■■■■■■
@router.delete('/{room_id}', status_code=status.HTTP_204_NO_CONTENT)
def delete_room(room_id: int,db : Session = Depends(get_db),_ = Depends(require_admin)):
    room = db.get(Room, room_id)
    if not room:
        raise HTTPException(status.HTTP_404_NOT_FOUND,
            'Salle introuvable')
    room.is_active = False # soft delete
    db.commit()


# ■■ Ajouter une indisponibilité ■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■
@router.post('/{room_id}/unavailabilities',
response_model=UnavailabilityOut,
status_code=status.HTTP_201_CREATED)
def add_unavailability(room_id: int, body: UnavailabilityCreate,db: Session = Depends(get_db),_ = Depends(require_admin)):
    if not db.get(Room, room_id):
        raise HTTPException(404, 'Salle introuvable')
    if body.end_dt <= body.start_dt:
        raise HTTPException(422, 'end_dt doit etre apres start_dt')
    u = RoomUnavailability(
        room_id=room_id, start_dt=body.start_dt,
        end_dt=body.end_dt, reason=body.reason)
    db.add(u); db.commit(); db.refresh(u)
    return u

# ■■ Lister les indisponibilités ■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■
@router.get('/{room_id}/unavailabilities',
response_model=List[UnavailabilityOut])
def list_unavailabilities(room_id: int,db: Session = Depends(get_db),_ = Depends(require_admin)):
    return db.query(RoomUnavailability).filter(
        RoomUnavailability.room_id == room_id).all()

# ■■ Supprimer une indisponibilité ■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■
@router.delete('/unavailabilities/{unavail_id}',
status_code=status.HTTP_204_NO_CONTENT)
def delete_unavailability(unavail_id: int,db: Session = Depends(get_db),_ = Depends(require_admin)):
    u = db.get(RoomUnavailability, unavail_id)
    if not u:
        raise HTTPException(404, 'Indisponibilite introuvable')
    db.delete(u); db.commit()

