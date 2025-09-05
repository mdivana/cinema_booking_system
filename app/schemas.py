from datetime import datetime
from pydantic import BaseModel, Field
from typing import Optional, List


class RoomBase(BaseModel):
	name: str
	rows: int = Field(ge=1)
	seats_per_row: int = Field(ge=1)


class RoomCreate(RoomBase):
	pass


class RoomUpdate(BaseModel):
	name: Optional[str] = None
	rows: Optional[int] = Field(default=None, ge=1)
	seats_per_row: Optional[int] = Field(default=None, ge=1)


class RoomOut(RoomBase):
	id: int

	class Config:
		from_attributes = True


class MovieBase(BaseModel):
	title: str
	poster_url: Optional[str] = None
	description: Optional[str] = None


class MovieCreate(MovieBase):
	pass


class MovieUpdate(BaseModel):
	title: Optional[str] = None
	poster_url: Optional[str] = None
	description: Optional[str] = None


class MovieOut(MovieBase):
	id: int

	class Config:
		from_attributes = True


class ShowTimeBase(BaseModel):
	room_id: int
	movie_id: int
	start_time: datetime


class ShowTimeCreate(ShowTimeBase):
	pass


class ShowTimeOut(BaseModel):
	id: int
	room_id: int
	movie_id: int
	start_time: datetime

	class Config:
		from_attributes = True


class ScheduleItem(BaseModel):
	showtime_id: int
	start_time: datetime
	movie_title: str
	movie_poster_url: Optional[str]


class SeatStatus(BaseModel):
	row_number: int
	seat_number: int
	is_booked: bool


class SeatsAvailability(BaseModel):
	showtime_id: int
	room_id: int
	rows: int
	seats_per_row: int
	seats: List[SeatStatus]


class BookingCreate(BaseModel):
	row_number: int = Field(ge=1)
	seat_number: int = Field(ge=1)


class BookingOut(BaseModel):
	id: int
	showtime_id: int
	row_number: int
	seat_number: int
	booked_at: datetime

	class Config:
		from_attributes = True

