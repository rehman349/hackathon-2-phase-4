import asyncio
from mcp.server import Server
from mcp.types import TextContent, Tool, ArgumentsSchema
from typing import Dict, Any, List
from sqlmodel import select
from models import Task, User
from database import async_engine
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy.orm import sessionmaker
import json
import os
from dotenv import load_dotenv

load_dotenv()

# Initialize MCP server
server = Server("todo-mcp-server")

# Define the schema for each tool
add_task_schema = ArgumentsSchema(
    properties={
        "user_id": {"type": "string", "description": "The user ID"},
        "title": {"type": "string", "description": "The task title"},
        "description": {"type": "string", "description": "The task description (optional)"}
    },
    required=["user_id", "title"]
)

list_tasks_schema = ArgumentsSchema(
    properties={
        "user_id": {"type": "string", "description": "The user ID"},
        "status": {"type": "string", "enum": ["all", "pending", "completed"], "description": "Filter tasks by status"}
    },
    required=["user_id"]
)

complete_task_schema = ArgumentsSchema(
    properties={
        "user_id": {"type": "string", "description": "The user ID"},
        "task_id": {"type": "integer", "description": "The task ID to complete"}
    },
    required=["user_id", "task_id"]
)

delete_task_schema = ArgumentsSchema(
    properties={
        "user_id": {"type": "string", "description": "The user ID"},
        "task_id": {"type": "integer", "description": "The task ID to delete"}
    },
    required=["user_id", "task_id"]
)

update_task_schema = ArgumentsSchema(
    properties={
        "user_id": {"type": "string", "description": "The user ID"},
        "task_id": {"type": "integer", "description": "The task ID to update"},
        "title": {"type": "string", "description": "New title for the task (optional)"},
        "description": {"type": "string", "description": "New description for the task (optional)"}
    },
    required=["user_id", "task_id"]
)


@server.list_tools()
async def list_tools() -> List[Tool]:
    """List all available tools."""
    return [
        Tool(
            name="add_task",
            description="Create a new task",
            inputSchema=add_task_schema
        ),
        Tool(
            name="list_tasks",
            description="Retrieve tasks from the list",
            inputSchema=list_tasks_schema
        ),
        Tool(
            name="complete_task",
            description="Mark a task as complete",
            inputSchema=complete_task_schema
        ),
        Tool(
            name="delete_task",
            description="Remove a task from the list",
            inputSchema=delete_task_schema
        ),
        Tool(
            name="update_task",
            description="Modify task title or description",
            inputSchema=update_task_schema
        )
    ]


@server.call_tool()
async def call_tool(name: str, arguments: Dict[str, Any]) -> List[TextContent]:
    """Handle tool calls."""
    if name == "add_task":
        return [TextContent(
            type="text",
            text=json.dumps(await add_task_handler(arguments))
        )]
    elif name == "list_tasks":
        return [TextContent(
            type="text",
            text=json.dumps(await list_tasks_handler(arguments))
        )]
    elif name == "complete_task":
        return [TextContent(
            type="text",
            text=json.dumps(await complete_task_handler(arguments))
        )]
    elif name == "delete_task":
        return [TextContent(
            type="text",
            text=json.dumps(await delete_task_handler(arguments))
        )]
    elif name == "update_task":
        return [TextContent(
            type="text",
            text=json.dumps(await update_task_handler(arguments))
        )]
    else:
        return [TextContent(type="text", text=json.dumps({"error": f"Unknown tool: {name}"})]


async def add_task_handler(args: Dict[str, Any]) -> Dict[str, Any]:
    """Handle adding a new task."""
    user_id = args["user_id"]
    title = args["title"]
    description = args.get("description", "")

    async with AsyncSession(async_engine) as session:
        # Verify user exists
        result = await session.execute(select(User).where(User.id == user_id))
        user = result.scalar_one_or_none()
        if not user:
            return {"error": "User not found"}

        # Create new task
        task = Task(
            user_id=user_id,
            title=title,
            description=description,
            completed=False
        )
        session.add(task)
        await session.commit()
        await session.refresh(task)

        return {
            "task_id": task.id,
            "status": "created",
            "title": task.title
        }


async def list_tasks_handler(args: Dict[str, Any]) -> List[Dict[str, Any]]:
    """Handle listing tasks."""
    user_id = args["user_id"]
    status_filter = args.get("status", "all")

    async with AsyncSession(async_engine) as session:
        # Build query
        query = select(Task).where(Task.user_id == user_id)

        if status_filter == "pending":
            query = query.where(Task.completed == False)
        elif status_filter == "completed":
            query = query.where(Task.completed == True)

        result = await session.execute(query)
        tasks = result.scalars().all()

        return [
            {
                "id": task.id,
                "title": task.title,
                "description": task.description,
                "completed": task.completed
            }
            for task in tasks
        ]


async def complete_task_handler(args: Dict[str, Any]) -> Dict[str, Any]:
    """Handle completing a task."""
    user_id = args["user_id"]
    task_id = args["task_id"]

    async with AsyncSession(async_engine) as session:
        # Get task and verify ownership
        result = await session.execute(select(Task).where(Task.id == task_id))
        task = result.scalar_one_or_none()
        if not task:
            return {"error": "Task not found"}
        if task.user_id != user_id:
            return {"error": "Not authorized to update this task"}

        # Update task
        task.completed = True
        await session.commit()
        await session.refresh(task)

        return {
            "task_id": task.id,
            "status": "completed",
            "title": task.title
        }


async def delete_task_handler(args: Dict[str, Any]) -> Dict[str, Any]:
    """Handle deleting a task."""
    user_id = args["user_id"]
    task_id = args["task_id"]

    async with AsyncSession(async_engine) as session:
        # Get task and verify ownership
        result = await session.execute(select(Task).where(Task.id == task_id))
        task = result.scalar_one_or_none()
        if not task:
            return {"error": "Task not found"}
        if task.user_id != user_id:
            return {"error": "Not authorized to delete this task"}

        # Delete task
        await session.delete(task)
        await session.commit()

        return {
            "task_id": task_id,
            "status": "deleted",
            "title": task.title
        }


async def update_task_handler(args: Dict[str, Any]) -> Dict[str, Any]:
    """Handle updating a task."""
    user_id = args["user_id"]
    task_id = args["task_id"]
    title = args.get("title")
    description = args.get("description")

    async with AsyncSession(async_engine) as session:
        # Get task and verify ownership
        result = await session.execute(select(Task).where(Task.id == task_id))
        task = result.scalar_one_or_none()
        if not task:
            return {"error": "Task not found"}
        if task.user_id != user_id:
            return {"error": "Not authorized to update this task"}

        # Update fields that were provided
        if title is not None:
            task.title = title
        if description is not None:
            task.description = description

        await session.commit()
        await session.refresh(task)

        return {
            "task_id": task.id,
            "status": "updated",
            "title": task.title
        }