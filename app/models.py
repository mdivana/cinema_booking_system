from datetime import datetime
from typing import Optional
from sqlalchemy import Integer, String, DateTime, ForeignKey, UniqueConstraint
from sqlalchemy.orm import relationship, Mapped, mapped_column

from .database import Base


class Room(Base):
	__tablename__ = "rooms"

	id: Mapped[int] = mapped_column(Integer, primary_key=True, index=True)
	name: Mapped[str] = mapped_column(String(100), unique=True, nullable=False)
	rows: Mapped[int] = mapped_column(Integer, nullable=False, default=10)
	seats_per_row: Mapped[int] = mapped_column(Integer, nullable=False, default=8)

	showtimes: Mapped[list["ShowTime"]] = relationship("ShowTime", back_populates="room")


class Movie(Base):
	__tablename__ = "movies"

	id: Mapped[int] = mapped_column(Integer, primary_key=True, index=True)
	title: Mapped[str] = mapped_column(String(200), nullable=False)
	poster_url: Mapped[Optional[str]] = mapped_column(String(500), nullable=True)
	description: Mapped[Optional[str]] = mapped_column(String(2000), nullable=True)

	showtimes: Mapped[list["ShowTime"]] = relationship("ShowTime", back_populates="movie")


class ShowTime(Base):
	__tablename__ = "showtimes"

	id: Mapped[int] = mapped_column(Integer, primary_key=True, index=True)
	room_id: Mapped[int] = mapped_column(ForeignKey("rooms.id", ondelete="CASCADE"), nullable=False)
	movie_id: Mapped[int] = mapped_column(ForeignKey("movies.id", ondelete="CASCADE"), nullable=False)
	start_time: Mapped[datetime] = mapped_column(DateTime(timezone=False), nullable=False)

	room: Mapped[Room] = relationship("Room", back_populates="showtimes")
	movie: Mapped[Movie] = relationship("Movie", back_populates="showtimes")
	bookings: Mapped[list["Booking"]] = relationship("Booking", back_populates="showtime", cascade="all, delete-orphan")


class Booking(Base):
	__tablename__ = "bookings"
	__table_args__ = (
		UniqueConstraint("showtime_id", "row_number", "seat_number", name="uq_showtime_seat"),
	)

	id: Mapped[int] = mapped_column(Integer, primary_key=True, index=True)
	showtime_id: Mapped[int] = mapped_column(ForeignKey("showtimes.id", ondelete="CASCADE"), nullable=False)
	row_number: Mapped[int] = mapped_column(Integer, nullable=False)
	seat_number: Mapped[int] = mapped_column(Integer, nullable=False)
	booked_at: Mapped[datetime] = mapped_column(DateTime(timezone=False), default=datetime.utcnow, nullable=False)

	showtime: Mapped[ShowTime] = relationship("ShowTime", back_populates="bookings")
