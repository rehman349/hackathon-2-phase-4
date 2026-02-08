# Task CRUD Feature Specification

## Purpose
Implement full Create, Read, Update, Delete functionality for user tasks.

## Requirements
- Create new tasks with title and description
- View list of user's tasks
- Update existing tasks
- Delete tasks
- Mark tasks as completed/incomplete
- Filter tasks by status

## Data Model
Task:
- id: string (UUID)
- title: string (required, max 255 chars)
- description: string (optional, max 1000 chars)
- completed: boolean (default: false)
- createdAt: datetime (auto-generated)
- updatedAt: datetime (auto-generated)
- userId: string (foreign key to user)

## Endpoints
- GET /api/tasks - Get user's tasks
- POST /api/tasks - Create new task
- PUT /api/tasks/{id} - Update task
- DELETE /api/tasks/{id} - Delete task
- PATCH /api/tasks/{id}/toggle - Toggle task completion status

## Permissions
- Users can only access their own tasks
- Authentication required for all endpoints
- Unauthorized access returns 401

## Validation
- Title is required and must be between 1-255 characters
- Description must be 0-1000 characters if provided
- Task ID must be valid UUID format