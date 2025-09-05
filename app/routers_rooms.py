from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import List

from .database import get_db
from . import schemas, crud, models

router = APIRouter(prefix="/rooms", tags=["rooms"])


@router.get("/", response_model=List[schemas.RoomOut])
def list_rooms(db: Session = Depends(get_db)):
	return crud.list_rooms(db)


@router.post("/", response_model=schemas.RoomOut)
def create_room(payload: schemas.RoomCreate, db: Session = Depends(get_db)):
	return crud.create_room(db, name=payload.name, rows=payload.rows, seats_per_row=payload.seats_per_row)


@router.get("/{room_id}", response_model=schemas.RoomOut)
def get_room(room_id: int, db: Session = Depends(get_db)):
	room = crud.get_room(db, room_id)
	if not room:
		raise HTTPException(status_code=404, detail="Room not found")
	return room


@router.patch("/{room_id}", response_model=schemas.RoomOut)
def update_room(room_id: int, payload: schemas.RoomUpdate, db: Session = Depends(get_db)):
	room = crud.get_room(db, room_id)
	if not room:
		raise HTTPException(status_code=404, detail="Room not found")
	return crud.update_room(db, room, name=payload.name, rows=payload.rows, seats_per_row=payload.seats_per_row)


@router.delete("/{room_id}")
def delete_room(room_id: int, db: Session = Depends(get_db)):
	room = crud.get_room(db, room_id)
	if not room:
		raise HTTPException(status_code=404, detail="Room not found")
	crud.delete_room(db, room)
	return {"ok": True}


@router.get("/{room_id}/schedule", response_model=List[schemas.ScheduleItem])
def list_schedule(room_id: int, db: Session = Depends(get_db)):
	room = crud.get_room(db, room_id)
	if not room:
		raise HTTPException(status_code=404, detail="Room not found")
	showtimes = crud.list_showtimes_for_room(db, room_id)
	items: List[schemas.ScheduleItem] = []
	for st in showtimes:
		items.append(
			schemas.ScheduleItem(
				showtime_id=st.id,
				start_time=st.start_time,
				movie_title=st.movie.title,
				movie_poster_url=st.movie.poster_url,
			)
		)
	return items

