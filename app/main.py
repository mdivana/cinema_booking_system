from datetime import datetime, timedelta
from fastapi import FastAPI
from sqlalchemy.orm import Session

from .database import engine, Base, SessionLocal
from . import models, crud
from .routers_rooms import router as rooms_router
from .routers_movies import router as movies_router
from .routers_showtimes import router as showtimes_router

app = FastAPI(title="Cinema Booking System")

app.include_router(rooms_router)
app.include_router(movies_router)
app.include_router(showtimes_router)


@app.on_event("startup")
def on_startup():
	# Create tables
	Base.metadata.create_all(bind=engine)
	# Seed initial data if empty
	db: Session = SessionLocal()
	try:
		if not db.query(models.Room).first():
			red = crud.create_room(db, name="Red Room", rows=10, seats_per_row=8)
			blue = crud.create_room(db, name="Blue Room", rows=12, seats_per_row=10)
			green = crud.create_room(db, name="Green Room", rows=8, seats_per_row=8)
		if not db.query(models.Movie).first():
			m1 = crud.create_movie(db, title="Movie 1", poster_url="https://example.com/poster1.jpg", description="Action thriller")
			m2 = crud.create_movie(db, title="Movie 2", poster_url="https://example.com/poster2.jpg", description="Comedy")
			m3 = crud.create_movie(db, title="Movie 3", poster_url="https://example.com/poster3.jpg", description="Drama")
			# Create showtimes for today
			rooms = db.query(models.Room).all()
			base_time = datetime.now().replace(minute=0, second=0, microsecond=0)
			for room in rooms:
				crud.create_showtime(db, room_id=room.id, movie_id=m1.id, start_time=base_time.replace(hour=12))
				crud.create_showtime(db, room_id=room.id, movie_id=m2.id, start_time=base_time.replace(hour=14))
				crud.create_showtime(db, room_id=room.id, movie_id=m3.id, start_time=base_time.replace(hour=16, minute=30))
				crud.create_showtime(db, room_id=room.id, movie_id=m1.id, start_time=base_time.replace(hour=19))
	finally:
		db.close()


@app.get("/")
def root():
	return {"message": "Cinema Booking System API"}

