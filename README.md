# Social Media API

A RESTful Social Media API built with FastAPI, PostgreSQL, SQLAlchemy, JWT Authentication, and RBAC.

---

## Features

- User Authentication (JWT)
- User CRUD
- Role-Based Access Control (Admin/User)
- Post CRUD
- Comment CRUD
- Ownership Authorization
- Swagger Documentation
- Pytest API Testing

---

## Tech Stack

- Python 3.x
- FastAPI
- SQLAlchemy
- PostgreSQL
- Alembic
- Pydantic
- JWT Authentication
- Pytest

---

## Installation

### Clone Repository

```bash
git clone <repository-url>
cd project2_day1
```

### Create Virtual Environment

```bash
python -m venv .venv
```

### Activate Virtual Environment

Windows

```bash
.venv\Scripts\activate
```

Linux / macOS

```bash
source .venv/bin/activate
```

### Install Dependencies

```bash
pip install -r requirements.txt
```

---

## Environment Variables

Create a `.env` file.

Example

```env
DATABASE_URL=postgresql+psycopg://username:password@localhost/social_media
SECRET_KEY=your_secret_key
ALGORITHM=HS256
ACCESS_TOKEN_EXPIRE_MINUTES=30
```

---

## Database Migration

Generate migration

```bash
alembic revision --autogenerate -m "message"
```

Apply migration

```bash
alembic upgrade head
```

---

## Run the Application

```bash
uvicorn app.main:app --reload
```

Server

```
http://127.0.0.1:8000
```

Swagger

```
http://127.0.0.1:8000/docs
```

ReDoc

```
http://127.0.0.1:8000/redoc
```

---

## API Endpoints

### Authentication

- POST `/auth/signup`
- POST `/auth/login`

### Users

- GET `/users/me`
- PATCH `/users/me`
- PUT `/users/me`
- DELETE `/users/me`

### Posts

- POST `/posts`
- GET `/posts`
- GET `/posts/{id}`
- PATCH `/posts/{id}`
- DELETE `/posts/{id}`

### Comments

- POST `/comments`
- GET `/comments`
- PATCH `/comments/{id}`
- DELETE `/comments/{id}`

---

## Running Tests

Run all tests

```bash
pytest
```
```bash
pytest -v
```

---

## Project Structure

```
app/
├── routers/
├── models/
├── schemas/
├── services/
├── dependencies/
├── core/
├── exceptions/
└── main.py

tests/
├── conftest.py
├── test_auth.py
└── test_posts.py
```

