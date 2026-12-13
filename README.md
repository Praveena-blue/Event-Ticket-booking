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

### 1. Login
![Login](screenshots/1-login.png)

### 2. Admin panel
![Admin](screenshots/2-admin.png)

### 3. Events
![Events](screenshots/3-events.png)

### 4. Booking
![Booking](screenshots/4-booking.png)

### 5. Sold out
![Sold out](screenshots/5-sold-out.png)

### 6. My Bookings
![My Bookings](screenshots/6-my-bookings.png)

## My AI Usage

### Which AI tools I used
- **Claude (Anthropic)**, in the chat interface. This was the only AI tool I used.

### How I used it
- I uploaded the assessment PDF and asked Claude for step-by-step guidance, one step at a time. It guided me like a real person, and I am really happy with it.
- Claude suggested the tech stack, the folder structure and the data model.
- For the backend we followed Red, Green, Refactor. Claude drafted the pytest tests first, I ran them and saw them fail, then Claude drafted the code and I pasted it in and ran the tests until they passed (register, login, JWT guards, events, booking, cancellation, search).
- Claude drafted the React pages and components (login, register, events with search, booking modal, My Bookings, admin panel).
- Claude helped me debug problems such as the PowerShell execution policy, a failed pip download, a wrongly named file, and code pasted into the wrong file.
- I made the choices about the stack, colours and sample events, typed the commands, ran every test and checked the app in the browser.

### Extent of AI help
Claude guided me through almost the whole project, step by step. It wrote most of the test code and the application code (backend and frontend), and I pasted it into my files, ran it, and fixed the problems that came up. I made the decisions about the stack, the design colours, the sample data and when to commit. I did not write most of the code from scratch, and I am studying every file so I can explain it in the interview.

### Co-author trailers
Most commits from the database step onward include `Co-authored-by: Claude`. My first few commits (project structure, dependencies, health check) were made before I added the trailer, so they do not have it.

### Reflection
AI made me much faster, and writing tests first showed me what each feature had to do. The downside is that AI wrote much of the code, so I have to work hard to understand it. I am studying the booking service, JWT guards and cancel rules so I can explain them in my own words. I also learned that AI output needs checking, because some steps failed from small mistakes that I had to find and fix.

### Known limitations
- The JWT secret is written in the code and should move to a `.env` file.
- There are no frontend tests yet, only backend tests.
- There is no password reset feature.
- The app is not deployed. It runs locally only.

### AI chat history
See the `prompts/` folder.