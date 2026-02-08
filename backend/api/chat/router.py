from fastapi import APIRouter, Depends, HTTPException, status
from typing import List, Optional
import uuid
from datetime import datetime
from sqlmodel import Session, select
from database import get_session
from models import Task, Conversation, Message
from schemas.conversation import ChatRequest, ChatResponse
from core.auth import get_current_user_id
from openai import OpenAI
import os
from dotenv import load_dotenv
import json
import httpx

load_dotenv()

chat_router = APIRouter()

@chat_router.post("/{user_id}/chat", response_model=ChatResponse)
def chat(
    user_id: str,
    chat_request: ChatRequest,
    current_user_id: str = Depends(get_current_user_id),
    session: Session = Depends(get_session)
):
    # Verify that the user_id in the path matches the authenticated user
    if current_user_id != user_id:
        raise HTTPException(status_code=403, detail="Not authorized to access this conversation")
    
    # Get or create conversation
    conversation_id = chat_request.conversation_id
    if conversation_id:
        conversation = session.get(Conversation, conversation_id)
        if not conversation or conversation.user_id != user_id:
            raise HTTPException(status_code=404, detail="Conversation not found")
    else:
        # Create new conversation
        conversation = Conversation(user_id=user_id)
        session.add(conversation)
        session.commit()
        session.refresh(conversation)
        conversation_id = conversation.id
    
    # Store user message
    user_message = Message(
        user_id=user_id,
        conversation_id=conversation_id,
        role="user",
        content=chat_request.message
    )
    session.add(user_message)
    session.commit()
    
    # Get conversation history
    conversation_history = session.exec(
        select(Message)
        .where(Message.conversation_id == conversation_id)
        .order_by(Message.created_at)
    ).all()
    
    # Prepare messages for the AI agent
    messages = [{"role": "system", "content": "You are a helpful assistant that helps users manage their tasks. You can add, list, complete, delete, and update tasks. Always respond with helpful and friendly messages. You have access to tools that can perform these operations via an MCP server."}]
    for msg in conversation_history:
        messages.append({
            "role": msg.role,
            "content": msg.content
        })
    
    # Add the new user message
    messages.append({
        "role": "user",
        "content": chat_request.message
    })
    
    # Initialize OpenAI client
    client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))
    
    try:
        # Call OpenAI with tools that connect to the MCP server
        response = client.chat.completions.create(
            model="gpt-3.5-turbo",
            messages=messages,
            tools=[
                {
                    "type": "function",
                    "function": {
                        "name": "add_task",
                        "description": "Add a new task to the user's list",
                        "parameters": {
                            "type": "object",
                            "properties": {
                                "user_id": {"type": "string", "description": "The user ID"},
                                "title": {"type": "string", "description": "The task title"},
                                "description": {"type": "string", "description": "The task description (optional)"}
                            },
                            "required": ["user_id", "title"]
                        }
                    }
                },
                {
                    "type": "function",
                    "function": {
                        "name": "list_tasks",
                        "description": "List tasks for the user",
                        "parameters": {
                            "type": "object",
                            "properties": {
                                "user_id": {"type": "string", "description": "The user ID"},
                                "status": {"type": "string", "enum": ["all", "pending", "completed"], "description": "Filter tasks by status"}
                            },
                            "required": ["user_id"]
                        }
                    }
                },
                {
                    "type": "function",
                    "function": {
                        "name": "complete_task",
                        "description": "Mark a task as complete",
                        "parameters": {
                            "type": "object",
                            "properties": {
                                "user_id": {"type": "string", "description": "The user ID"},
                                "task_id": {"type": "integer", "description": "The task ID to complete"}
                            },
                            "required": ["user_id", "task_id"]
                        }
                    }
                },
                {
                    "type": "function",
                    "function": {
                        "name": "delete_task",
                        "description": "Delete a task from the user's list",
                        "parameters": {
                            "type": "object",
                            "properties": {
                                "user_id": {"type": "string", "description": "The user ID"},
                                "task_id": {"type": "integer", "description": "The task ID to delete"}
                            },
                            "required": ["user_id", "task_id"]
                        }
                    }
                },
                {
                    "type": "function",
                    "function": {
                        "name": "update_task",
                        "description": "Update a task's title or description",
                        "parameters": {
                            "type": "object",
                            "properties": {
                                "user_id": {"type": "string", "description": "The user ID"},
                                "task_id": {"type": "integer", "description": "The task ID to update"},
                                "title": {"type": "string", "description": "New title for the task (optional)"},
                                "description": {"type": "string", "description": "New description for the task (optional)"}
                            },
                            "required": ["user_id", "task_id"]
                        }
                    }
                }
            ],
            tool_choice="auto",
            temperature=0.7
        )
        
        # Extract the response
        response_message = response.choices[0].message
        
        # Check if the model wants to call a function
        tool_calls = []
        if response_message.tool_calls:
            for tool_call in response_message.tool_calls:
                function_name = tool_call.function.name
                function_args = json.loads(tool_call.function.arguments)
                
                # Execute the function via the MCP server
                result = execute_mcp_tool(function_name, function_args)
                
                # Add the result to the conversation
                messages.append({
                    "role": "tool",
                    "content": json.dumps(result),
                    "tool_call_id": tool_call.id
                })
                
                # Record the tool call
                tool_calls.append({
                    "name": function_name,
                    "arguments": function_args
                })
            
            # Get final response from the model with the tool results
            second_response = client.chat.completions.create(
                model="gpt-3.5-turbo",
                messages=messages,
                temperature=0.7
            )
            final_response = second_response.choices[0].message.content
        else:
            # No function was called, just return the model's response
            final_response = response_message.content
    
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error processing chat: {str(e)}")
    
    # Store assistant response
    assistant_message = Message(
        user_id=user_id,
        conversation_id=conversation_id,
        role="assistant",
        content=final_response
    )
    session.add(assistant_message)
    session.commit()
    
    # Update conversation timestamp
    conversation.updated_at = datetime.utcnow()
    session.add(conversation)
    session.commit()
    
    return ChatResponse(
        conversation_id=conversation_id,
        response=final_response,
        tool_calls=tool_calls
    )


def execute_mcp_tool(tool_name: str, arguments: dict) -> dict:
    """
    Execute a tool via the MCP server
    """
    try:
        # In a real implementation, this would connect to the MCP server
        # For now, we'll simulate the connection by calling our local handlers
        if tool_name == "add_task":
            # Simulate calling the MCP server
            from database import get_session
            from sqlmodel import Session
            with get_session() as session:
                result = add_task_handler(session, arguments)
        elif tool_name == "list_tasks":
            from database import get_session
            from sqlmodel import Session
            with get_session() as session:
                result = list_tasks_handler(session, arguments)
        elif tool_name == "complete_task":
            from database import get_session
            from sqlmodel import Session
            with get_session() as session:
                result = complete_task_handler(session, arguments)
        elif tool_name == "delete_task":
            from database import get_session
            from sqlmodel import Session
            with get_session() as session:
                result = delete_task_handler(session, arguments)
        elif tool_name == "update_task":
            from database import get_session
            from sqlmodel import Session
            with get_session() as session:
                result = update_task_handler(session, arguments)
        else:
            result = {"error": f"Unknown tool: {tool_name}"}
        
        return result
    except Exception as e:
        return {"error": f"Error executing tool {tool_name}: {str(e)}"}


# Helper functions to handle the tool calls
def add_task_handler(session: Session, args: dict):
    """Handle adding a new task."""
    user_id = args["user_id"]
    title = args["title"]
    description = args.get("description", "")

    # Create new task
    task = Task(
        user_id=user_id,
        title=title,
        description=description,
        completed=False
    )
    session.add(task)
    session.commit()
    session.refresh(task)

    return {
        "task_id": task.id,
        "status": "created",
        "title": task.title
    }


def list_tasks_handler(session: Session, args: dict):
    """Handle listing tasks."""
    user_id = args["user_id"]
    status_filter = args.get("status", "all")

    # Build query
    query = select(Task).where(Task.user_id == user_id)

    if status_filter == "pending":
        query = query.where(Task.completed == False)
    elif status_filter == "completed":
        query = query.where(Task.completed == True)

    tasks = session.exec(query).all()

    return [
        {
            "id": task.id,
            "title": task.title,
            "description": task.description,
            "completed": task.completed
        }
        for task in tasks
    ]


def complete_task_handler(session: Session, args: dict):
    """Handle completing a task."""
    user_id = args["user_id"]
    task_id = args["task_id"]

    # Get task and verify ownership
    task = session.get(Task, task_id)
    if not task:
        return {"error": "Task not found"}
    if task.user_id != user_id:
        return {"error": "Not authorized to update this task"}

    # Update task
    task.completed = True
    session.add(task)
    session.commit()
    session.refresh(task)

    return {
        "task_id": task.id,
        "status": "completed",
        "title": task.title
    }


def delete_task_handler(session: Session, args: dict):
    """Handle deleting a task."""
    user_id = args["user_id"]
    task_id = args["task_id"]

    # Get task and verify ownership
    task = session.get(Task, task_id)
    if not task:
        return {"error": "Task not found"}
    if task.user_id != user_id:
        return {"error": "Not authorized to delete this task"}

    # Delete task
    session.delete(task)
    session.commit()

    return {
        "task_id": task_id,
        "status": "deleted",
        "title": task.title
    }


def update_task_handler(session: Session, args: dict):
    """Handle updating a task."""
    user_id = args["user_id"]
    task_id = args["task_id"]
    title = args.get("title")
    description = args.get("description")

    # Get task and verify ownership
    task = session.get(Task, task_id)
    if not task:
        return {"error": "Task not found"}
    if task.user_id != user_id:
        return {"error": "Not authorized to update this task"}

    # Update fields that were provided
    if title is not None:
        task.title = title
    if description is not None:
        task.description = description

    session.add(task)
    session.commit()
    session.refresh(task)

    return {
        "task_id": task.id,
        "status": "updated",
        "title": task.title
    }