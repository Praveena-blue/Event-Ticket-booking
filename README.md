 # Event Ticket Booking System

A full-stack web app where users can browse upcoming events, book tickets, and cancel bookings, while admins manage events and seats.

## Tech stack

- **Backend:** Python, FastAPI, SQLAlchemy
- **Database:** SQLite (file-based, `event_booking.db`)
- **Auth:** JWT tokens, bcrypt password hashing
- **Tests:** pytest, pytest-cov
- **Frontend:** React, Vite, Tailwind CSS, React Router

## Features

- Register and log in (JWT)
- Admin only: add, update and delete events, and add seats
- View upcoming events, and search by name, venue, category, date range and price range
- Book tickets (seats are reduced with an atomic update, so seats cannot be oversold)
- Rules: unique event code, ticket count must be a whole number of at least 1 and no more than the seats left, no booking of past events
- My Bookings, with cancel (only the owner, only before the event starts, not twice, seats are returned)

## Setup

### Backend

```
cd backend
python -m venv venv
venv\Scripts\Activate.ps1
pip install -r requirements.txt
python create_admin.py
uvicorn app.main:app --reload
```

The API runs at `http://localhost:8000` and the docs at `http://localhost:8000/docs`.

`create_admin.py` creates a local admin account (`admin@example.com` / `Admin12345`). It is for local testing only.

### Frontend

```
cd frontend
npm install
npm run dev
```

The app runs at `http://localhost:5173`.

### Run the tests

```
cd backend
pytest --cov=app --cov-report=term-missing
```

## Test report

46 tests pass with **98% coverage** (293 statements, 5 missed).

## Screenshots

| | |
|---|---|
| Login | ![Login](screenshots/login.png) |
| Events | ![Events](screenshots/events.png) |
| Booking | ![Booking](screenshots/booking.png) |
| My Bookings | ![My Bookings](screenshots/my_bookings.png) |
| Admin | ![Admin](screenshots/admin.png) |
| Sold out | ![Sold out](screenshots/sold_out_ticket.png) |

 