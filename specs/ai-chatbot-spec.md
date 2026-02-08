# Todo AI Chatbot Specification

## Overview
This specification defines the implementation of an AI-powered chatbot interface for managing todos through natural language using MCP (Model Context Protocol) server architecture.

## Architecture
- Frontend: OpenAI ChatKit
- Backend: Python FastAPI
- AI Framework: OpenAI Agents SDK
- MCP Server: Official MCP SDK
- ORM: SQLModel
- Database: Neon Serverless PostgreSQL
- Authentication: Better Auth

## Database Models
### Task Model
- user_id (string, required)
- id (integer, primary key)
- title (string, required)
- description (string, optional)
- completed (boolean, default: false)
- created_at (timestamp)
- updated_at (timestamp)

### Conversation Model
- user_id (string, required)
- id (integer, primary key)
- created_at (timestamp)
- updated_at (timestamp)

### Message Model
- user_id (string, required)
- id (integer, primary key)
- conversation_id (integer, foreign key to Conversation)
- role (string: "user" or "assistant")
- content (string, required)
- created_at (timestamp)

## API Endpoints
### Chat Endpoint
- Method: POST
- Endpoint: `/api/{user_id}/chat`
- Description: Send message & get AI response

#### Request
| Field | Type | Required | Description |
|-------|------|----------|-------------|
| conversation_id | integer | No | Existing conversation ID (creates new if not provided) |
| message | string | Yes | User's natural language message |

#### Response
| Field | Type | Description |
|-------|------|-------------|
| conversation_id | integer | The conversation ID |
| response | string | AI assistant's response |
| tool_calls | array | List of MCP tools invoked |

## MCP Tools Specification
### Tool: add_task
- Purpose: Create a new task
- Parameters: user_id (string, required), title (string, required), description (string, optional)
- Returns: task_id, status, title

### Tool: list_tasks
- Purpose: Retrieve tasks from the list
- Parameters: user_id (string, required), status (string, optional: "all", "pending", "completed")
- Returns: Array of task objects

### Tool: complete_task
- Purpose: Mark a task as complete
- Parameters: user_id (string, required), task_id (integer, required)
- Returns: task_id, status, title

### Tool: delete_task
- Purpose: Remove a task from the list
- Parameters: user_id (string, required), task_id (integer, required)
- Returns: task_id, status, title

### Tool: update_task
- Purpose: Modify task title or description
- Parameters: user_id (string, required), task_id (integer, required), title (string, optional), description (string, optional)
- Returns: task_id, status, title

## Agent Behavior
- Task Creation: When user mentions adding/creating/remembering something, use add_task
- Task Listing: When user asks to see/show/list tasks, use list_tasks with appropriate filter
- Task Completion: When user says done/complete/finished, use complete_task
- Task Deletion: When user says delete/remove/cancel, use delete_task
- Task Update: When user says change/update/rename, use update_task
- Confirmation: Always confirm actions with friendly response
- Error Handling: Gracefully handle task not found and other errors

## Conversation Flow (Stateless Request Cycle)
1. Receive user message
2. Fetch conversation history from database
3. Build message array for agent (history + new message)
4. Store user message in database
5. Run agent with MCP tools
6. Agent invokes appropriate MCP tool(s)
7. Store assistant response in database
8. Return response to client
9. Server holds NO state (ready for next request)

## Natural Language Commands
The chatbot should understand and respond to:
- "Add a task to buy groceries" → Call add_task with title "Buy groceries"
- "Show me all my tasks" → Call list_tasks with status "all"
- "What's pending?" → Call list_tasks with status "pending"
- "Mark task 3 as complete" → Call complete_task with task_id 3
- "Delete the meeting task" → Call list_tasks first, then delete_task
- "Change task 1 to 'Call mom tonight'" → Call update_task with new title
- "I need to remember to pay bills" → Call add_task with title "Pay bills"
- "What have I completed?" → Call list_tasks with status "completed"