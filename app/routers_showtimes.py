from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from sqlalchemy.exc import IntegrityError
from typing import List

from .database import get_db
from . import schemas, crud

router = APIRouter(prefix="/showtimes", tags=["showtimes"])


@router.get("/{showtime_id}/seats", response_model=schemas.SeatsAvailability)
def get_seats(showtime_id: int, db: Session = Depends(get_db)):
	showtime = crud.get_showtime(db, showtime_id)
	if not showtime:
		raise HTTPException(status_code=404, detail="Showtime not found")
	booked = set(crud.list_booked_seats(db, showtime_id))
	seats: List[schemas.SeatStatus] = []
	for r in range(1, showtime.room.rows + 1):
		for s in range(1, showtime.room.seats_per_row + 1):
			seats.append(schemas.SeatStatus(row_number=r, seat_number=s, is_booked=(r, s) in booked))
	return schemas.SeatsAvailability(
		showtime_id=showtime.id,
		room_id=showtime.room_id,
		rows=showtime.room.rows,
		seats_per_row=showtime.room.seats_per_row,
		seats=seats,
	)


@router.post("/{showtime_id}/book", response_model=schemas.BookingOut, status_code=201)
def book_seat(showtime_id: int, payload: schemas.BookingCreate, db: Session = Depends(get_db)):
	showtime = crud.get_showtime(db, showtime_id)
	if not showtime:
		raise HTTPException(status_code=404, detail="Showtime not found")
	# validate bounds
	if payload.row_number < 1 or payload.row_number > showtime.room.rows:
		raise HTTPException(status_code=400, detail="Invalid row number")
	if payload.seat_number < 1 or payload.seat_number > showtime.room.seats_per_row:
		raise HTTPException(status_code=400, detail="Invalid seat number")
	try:
		booking = crud.create_booking(db, showtime, payload.row_number, payload.seat_number)
		return booking
	except IntegrityError:
		db.rollback()
		raise HTTPException(status_code=409, detail="Seat already booked for this showtime")

