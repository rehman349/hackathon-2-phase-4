# Project Guidelines

This is Phase II of a Todo hackathon project: full-stack web application.

## Structure
- `/frontend` - Next.js 16+ App Router application
- `/backend` - FastAPI backend
- `/specs` - Specifications and documentation

## Phases
Current phase: phase2-web (features: task-crud + authentication)

## Tech Stack
- Frontend: Next.js 16+, App Router, TypeScript, Tailwind CSS
- Backend: FastAPI, Python
- Authentication: Better Auth (JWT)
- Database: To be defined based on specs

## Architecture
- Server components by default
- Client components only when needed
- API calls through centralized client in /lib/api.ts
- Automatic JWT attachment to requests