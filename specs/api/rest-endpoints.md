# REST API Endpoints Specification

## Authentication Endpoints
- POST /api/auth/register
  - Request: { email: string, password: string, name?: string }
  - Response: { success: boolean, token?: string, error?: string }
- POST /api/auth/login
  - Request: { email: string, password: string }
  - Response: { success: boolean, token?: string, user?: User, error?: string }
- POST /api/auth/logout
  - Request: {}
  - Response: { success: boolean }
- GET /api/auth/me
  - Headers: Authorization: Bearer {token}
  - Response: { user: User }

## Task Endpoints
- GET /api/tasks
  - Headers: Authorization: Bearer {token}
  - Query params: completed?: boolean
  - Response: { tasks: Task[] }
- POST /api/tasks
  - Headers: Authorization: Bearer {token}
  - Request: { title: string, description?: string }
  - Response: { task: Task }
- PUT /api/tasks/{id}
  - Headers: Authorization: Bearer {token}
  - Request: { title?: string, description?: string, completed?: boolean }
  - Response: { task: Task }
- PATCH /api/tasks/{id}/toggle
  - Headers: Authorization: Bearer {token}
  - Response: { task: Task }
- DELETE /api/tasks/{id}
  - Headers: Authorization: Bearer {token}
  - Response: { success: boolean }

## User Object
{
  id: string,
  email: string,
  name: string,
  createdAt: string,
  updatedAt: string
}

## Task Object
{
  id: string,
  title: string,
  description: string,
  completed: boolean,
  createdAt: string,
  updatedAt: string,
  userId: string
}

## Error Responses
All error responses follow the format:
{
  error: string,
  message?: string,
  statusCode: number
}