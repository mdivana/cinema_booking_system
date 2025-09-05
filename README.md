# Cinema Booking System (FastAPI)

FastAPI backend implementing rooms, movies, showtimes, seat availability, and booking.

## Setup

```bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

### Postgres (recommended)

Option A: Docker
```bash
docker compose up -d db
```
This starts Postgres on port 5432 with DB `cinema` and user/password `postgres/postgres`.

Option B: Local Postgres
- Create database `cinema` and a user with access.
- Set `DATABASE_URL`, e.g.:
```bash
export DATABASE_URL="postgresql+psycopg://postgres:postgres@localhost:5432/cinema"
```

### Run the API
```bash
uvicorn app.main:app --reload
```

## Environment
- The app reads `DATABASE_URL` (SQLAlchemy URL). Default: `postgresql+psycopg://postgres:postgres@localhost:5432/cinema`.

## Endpoints (high-level)
- `GET /rooms/` — list rooms
- `POST /rooms/` — create room
- `GET /rooms/{room_id}` — get room
- `PATCH /rooms/{room_id}` — update room
- `DELETE /rooms/{room_id}` — delete room
- `GET /rooms/{room_id}/schedule` — list schedule for room (title, poster, time)

- `GET /movies/` — list movies
- `POST /movies/` — create movie
- `GET /movies/{movie_id}` — get movie
- `PATCH /movies/{movie_id}` — update movie
- `DELETE /movies/{movie_id}` — delete movie
- `POST /movies/showtimes` — create showtime (room_id, movie_id, start_time)

- `GET /showtimes/{showtime_id}/seats` — seat availability grid
- `POST /showtimes/{showtime_id}/book` — book a seat `{ row_number, seat_number }`

## Notes
- Unique constraint on bookings enforces concurrency safety per seat per showtime.
- On startup, the app creates tables and seeds example rooms, movies, and 4 showtimes per room.
- Interactive docs at `/docs` and `/redoc`.
