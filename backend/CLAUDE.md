# Backend Guidelines

## Tech Stack
- FastAPI
- SQLModel (ORM + Pydantic models)
- Neon PostgreSQL via DATABASE_URL env
- PyJWT or python-jose + passlib for JWT verification
- Better Auth integration for JWT tokens

## Architecture
- Database models in SQLModel
- Routes under /api/
- JSON responses
- Use HTTPException for errors
- Filter every task query by authenticated user_id
- JWT token verification using Better Auth secret

## File Structure
- `/models/` - SQLModel database models
- `/schemas/` - Pydantic schemas for API requests/responses
- `/api/` - API route definitions
- `/core/` - Core configurations and dependencies
- `/database.py` - Database session/engine setup

## Security
- JWT token verification for all protected endpoints
- Extract user_id from token claims
- Reject with 401 if invalid/missing token
- Reject with 403 if trying to access other user's resources
- Filter queries by authenticated user_id