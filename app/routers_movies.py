from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import List

from .database import get_db
from . import schemas, crud

router = APIRouter(prefix="/movies", tags=["movies"])


@router.get("/", response_model=List[schemas.MovieOut])
def list_movies(db: Session = Depends(get_db)):
	return crud.list_movies(db)


@router.post("/", response_model=schemas.MovieOut)
def create_movie(payload: schemas.MovieCreate, db: Session = Depends(get_db)):
	return crud.create_movie(db, title=payload.title, poster_url=payload.poster_url, description=payload.description)


@router.get("/{movie_id}", response_model=schemas.MovieOut)
def get_movie(movie_id: int, db: Session = Depends(get_db)):
	movie = crud.get_movie(db, movie_id)
	if not movie:
		raise HTTPException(status_code=404, detail="Movie not found")
	return movie


@router.patch("/{movie_id}", response_model=schemas.MovieOut)
def update_movie(movie_id: int, payload: schemas.MovieUpdate, db: Session = Depends(get_db)):
	movie = crud.get_movie(db, movie_id)
	if not movie:
		raise HTTPException(status_code=404, detail="Movie not found")
	return crud.update_movie(db, movie, title=payload.title, poster_url=payload.poster_url, description=payload.description)


@router.delete("/{movie_id}")
def delete_movie(movie_id: int, db: Session = Depends(get_db)):
	movie = crud.get_movie(db, movie_id)
	if not movie:
		raise HTTPException(status_code=404, detail="Movie not found")
	crud.delete_movie(db, movie)
	return {"ok": True}


@router.post("/showtimes", response_model=schemas.ShowTimeOut)
def create_showtime(payload: schemas.ShowTimeCreate, db: Session = Depends(get_db)):
	# simple endpoint to create a showtime
	return crud.create_showtime(db, room_id=payload.room_id, movie_id=payload.movie_id, start_time=payload.start_time)

