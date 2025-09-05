# Cinema Booking System (FastAPI)


## Quick Start (Docker)

```bash
# Clone and start the full stack
git clone <repository-url>
cd cinema_booking_system
docker compose up -d --build

# API available at http://localhost:8000
# Interactive docs at http://localhost:8000/docs
```

## API Endpoints

### Rooms
- `GET /rooms/` — List all rooms
- `POST /rooms/` — Create new room
- `GET /rooms/{room_id}` — Get room details
- `PATCH /rooms/{room_id}` — Update room
- `DELETE /rooms/{room_id}` — Delete room
- `GET /rooms/{room_id}/schedule` — Get room's movie schedule

### Movies
- `GET /movies/` — List all movies
- `POST /movies/` — Create new movie
- `GET /movies/{movie_id}` — Get movie details
- `PATCH /movies/{movie_id}` — Update movie
- `DELETE /movies/{movie_id}` — Delete movie
- `POST /movies/showtimes` — Create showtime

### Booking
- `GET /showtimes/{showtime_id}/seats` — Get seat availability
- `POST /showtimes/{showtime_id}/book` — Book a seat


## Sample Data

On startup, the system automatically creates:
- **3 Rooms**: Red Room (10×8), Blue Room (12×10), Green Room (8×8)
- **3 Movies**: Action thriller, Comedy, Drama
- **12 Showtimes**: 4 showtimes per room (12:00, 14:00, 16:30, 19:00)

## Example Usage

```bash
# List rooms
curl http://localhost:8000/rooms/

# Get room schedule
curl http://localhost:8000/rooms/1/schedule

# Check seat availability
curl http://localhost:8000/showtimes/1/seats

# Book a seat
curl -X POST http://localhost:8000/showtimes/1/book \
  -H "Content-Type: application/json" \
  -d '{"row_number":1,"seat_number":1}'
```

## API Documentation

- **Swagger UI**: http://localhost:8000/docs
- **ReDoc**: http://localhost:8000/redoc
- **OpenAPI JSON**: http://localhost:8000/openapi.json