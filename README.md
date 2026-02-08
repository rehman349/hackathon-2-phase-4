# Todo Application - Phase II

This is a full-stack Todo application built as part of a hackathon project. The application features user authentication and task management capabilities.

## Project Structure

```
├── frontend/           # Next.js frontend application
│   ├── app/            # Next.js App Router pages
│   ├── components/     # Reusable UI components
│   ├── lib/            # Utility functions and API client
│   └── ...
├── backend/            # FastAPI backend application
│   ├── api/            # API route definitions
│   ├── models/         # Database models
│   ├── schemas/        # Pydantic schemas
│   ├── core/           # Core configurations
│   └── ...
├── specs/              # Project specifications and documentation
│   ├── overview.md     # Project overview
│   ├── features/       # Feature specifications
│   ├── api/            # API specifications
│   └── database/       # Database schema
└── ...
```

## Features

- **User Authentication**: Complete authentication system with registration, login, and logout
- **Task Management**: Full CRUD operations for user tasks
- **Protected Routes**: Authentication required for task management
- **Responsive UI**: Clean, mobile-friendly interface
- **Type Safety**: TypeScript for frontend, Pydantic for backend

## Technology Stack

### Frontend
- Next.js 16+ with App Router
- React 19+
- TypeScript
- Tailwind CSS
- Better Auth for authentication

### Backend
- FastAPI
- SQLAlchemy
- JWT for authentication
- SQLite (default) or PostgreSQL

## Setup Instructions

### Frontend
1. Navigate to the frontend directory: `cd frontend`
2. Install dependencies: `npm install`
3. Create `.env.local` file with required environment variables
4. Start the development server: `npm run dev`

### Backend
1. Navigate to the backend directory: `cd backend`
2. Install dependencies: `pip install -r requirements.txt`
3. Create `.env` file with required environment variables
4. Start the development server: `uvicorn main:app --reload`

## Environment Variables

### Frontend (.env.local)
```
NEXT_PUBLIC_BETTER_AUTH_URL=http://localhost:3000
BETTER_AUTH_SECRET=your-super-secret-key-here
NEXT_PUBLIC_API_BASE_URL=http://localhost:8000/api
```

### Backend (.env)
```
DATABASE_URL=sqlite:///./todo_app.db
SECRET_KEY=your-super-secret-key-change-in-production
ALGORITHM=HS256
ACCESS_TOKEN_EXPIRE_MINUTES=30
```

## API Endpoints

### Authentication
- `POST /api/auth/register` - Register new user
- `POST /api/auth/login` - Login existing user
- `POST /api/auth/logout` - Logout current user
- `GET /api/auth/me` - Get current user info

### Tasks
- `GET /api/tasks` - Get user's tasks
- `POST /api/tasks` - Create new task
- `PUT /api/tasks/{id}` - Update task
- `PATCH /api/tasks/{id}/toggle` - Toggle task completion
- `DELETE /api/tasks/{id}` - Delete task

## Development

This project follows the specifications in the `/specs` directory. All features are implemented according to the documented requirements.