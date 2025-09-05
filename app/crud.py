from datetime import datetime
from typing import List, Optional, Tuple
from sqlalchemy.orm import Session
from sqlalchemy import select, func

from . import models


# Rooms

def list_rooms(db: Session) -> List[models.Room]:
	return db.scalars(select(models.Room).order_by(models.Room.name)).all()


def get_room(db: Session, room_id: int) -> Optional[models.Room]:
	return db.get(models.Room, room_id)


def create_room(db: Session, name: str, rows: int, seats_per_row: int) -> models.Room:
	room = models.Room(name=name, rows=rows, seats_per_row=seats_per_row)
	db.add(room)
	db.commit()
	db.refresh(room)
	return room


def update_room(db: Session, room: models.Room, *, name: Optional[str], rows: Optional[int], seats_per_row: Optional[int]) -> models.Room:
	if name is not None:
		room.name = name
	if rows is not None:
		room.rows = rows
	if seats_per_row is not None:
		room.seats_per_row = seats_per_row
	db.commit()
	db.refresh(room)
	return room


def delete_room(db: Session, room: models.Room) -> None:
	db.delete(room)
	db.commit()


# Movies

def list_movies(db: Session) -> List[models.Movie]:
	return db.scalars(select(models.Movie).order_by(models.Movie.title)).all()


def get_movie(db: Session, movie_id: int) -> Optional[models.Movie]:
	return db.get(models.Movie, movie_id)


def create_movie(db: Session, title: str, poster_url: Optional[str], description: Optional[str]) -> models.Movie:
	movie = models.Movie(title=title, poster_url=poster_url, description=description)
	db.add(movie)
	db.commit()
	db.refresh(movie)
	return movie


def update_movie(db: Session, movie: models.Movie, *, title: Optional[str], poster_url: Optional[str], description: Optional[str]) -> models.Movie:
	if title is not None:
		movie.title = title
	if poster_url is not None:
		movie.poster_url = poster_url
	if description is not None:
		movie.description = description
	db.commit()
	db.refresh(movie)
	return movie


def delete_movie(db: Session, movie: models.Movie) -> None:
	db.delete(movie)
	db.commit()


# ShowTimes

def create_showtime(db: Session, room_id: int, movie_id: int, start_time: datetime) -> models.ShowTime:
	showtime = models.ShowTime(room_id=room_id, movie_id=movie_id, start_time=start_time)
	db.add(showtime)
	db.commit()
	db.refresh(showtime)
	return showtime


def get_showtime(db: Session, showtime_id: int) -> Optional[models.ShowTime]:
	return db.get(models.ShowTime, showtime_id)


def list_showtimes_for_room(db: Session, room_id: int) -> List[models.ShowTime]:
	return db.scalars(select(models.ShowTime).where(models.ShowTime.room_id == room_id).order_by(models.ShowTime.start_time)).all()


# Bookings and seat availability

def list_booked_seats(db: Session, showtime_id: int) -> List[Tuple[int, int]]:
	rows = db.execute(
		select(models.Booking.row_number, models.Booking.seat_number)
		.where(models.Booking.showtime_id == showtime_id)
	).all()
	return [(r, s) for r, s in rows]


def create_booking(db: Session, showtime: models.ShowTime, row_number: int, seat_number: int) -> models.Booking:
	booking = models.Booking(showtime_id=showtime.id, row_number=row_number, seat_number=seat_number)
	db.add(booking)
	# Rely on unique constraint for concurrency safety
	db.commit()
	db.refresh(booking)
	return booking
