# Todo App Backend

This is the backend for the Todo application built with FastAPI.

## Getting Started

First, install the dependencies:

```bash
pip install -r requirements.txt
```

Or with pipenv:
```bash
pipenv install -r requirements.txt
```

Then, run the development server:

```bash
uvicorn main:app --reload
```

The server will start at [http://localhost:8000](http://localhost:8000).

## Environment Variables

Create a `.env` file in the backend directory with the following variables:

```env
DATABASE_URL=sqlite:///./todo_app.db
SECRET_KEY=your-super-secret-key-change-in-production
ALGORITHM=HS256
ACCESS_TOKEN_EXPIRE_MINUTES=30
```

## Features

- User authentication with JWT tokens
- Task management with full CRUD operations
- Protected endpoints requiring authentication
- Input validation and error handling