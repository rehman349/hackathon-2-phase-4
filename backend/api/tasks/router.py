from fastapi import APIRouter, Depends, HTTPException, status
from typing import List, Optional
import uuid
from datetime import datetime

from sqlmodel import Session, select
from database import get_session
from models.task import Task
from schemas.task import TaskCreate, TaskUpdate, TaskResponse, TaskToggle
from core.auth import get_current_user_id

tasks_router = APIRouter()

@tasks_router.get("/", response_model=List[TaskResponse])
def get_tasks(
    completed: Optional[bool] = None,
    sort: Optional[str] = "created_at",
    current_user_id: str = Depends(get_current_user_id),
    session: Session = Depends(get_session)
):
    # Build query filtering by user_id
    query = select(Task).where(Task.user_id == current_user_id)

    # Apply filters if provided
    if completed is not None:
        query = query.where(Task.completed == completed)

    # Apply sorting
    if sort == "created_at":
        query = query.order_by(Task.created_at.desc())
    elif sort == "updated_at":
        query = query.order_by(Task.updated_at.desc())
    elif sort == "title":
        query = query.order_by(Task.title)

    tasks = session.exec(query).all()

    # Convert to response models
    return [TaskResponse.model_validate(task) for task in tasks]

@tasks_router.post("/", response_model=TaskResponse)
def create_task(
    task_data: TaskCreate,
    current_user_id: str = Depends(get_current_user_id),
    session: Session = Depends(get_session)
):
    # Validate title length
    if len(task_data.title) < 1 or len(task_data.title) > 255:
        raise HTTPException(status_code=400, detail="Title must be between 1 and 255 characters")

    if task_data.description and len(task_data.description) > 1000:
        raise HTTPException(status_code=400, detail="Description must be 1000 characters or less")

    # Create new task with auto-generated ID
    db_task = Task(
        title=task_data.title,
        description=task_data.description,
        completed=task_data.completed,
        user_id=current_user_id
    )

    session.add(db_task)
    session.commit()
    session.refresh(db_task)

    return TaskResponse.model_validate(db_task)

@tasks_router.get("/{task_id}", response_model=TaskResponse)
def get_task(
    task_id: int,
    current_user_id: str = Depends(get_current_user_id),
    session: Session = Depends(get_session)
):
    # Get specific task for current user
    task = session.get(Task, task_id)

    if not task:
        raise HTTPException(status_code=404, detail="Task not found")

    # Verify ownership
    if task.user_id != current_user_id:
        raise HTTPException(status_code=403, detail="Not authorized to access this task")

    return TaskResponse.model_validate(task)

@tasks_router.put("/{task_id}", response_model=TaskResponse)
def update_task(
    task_id: int,
    task_update: TaskUpdate,
    current_user_id: str = Depends(get_current_user_id),
    session: Session = Depends(get_session)
):
    # Get task and verify ownership
    db_task = session.get(Task, task_id)

    if not db_task:
        raise HTTPException(status_code=404, detail="Task not found")

    if db_task.user_id != current_user_id:
        raise HTTPException(status_code=403, detail="Not authorized to update this task")

    # Validate title length if provided
    if task_update.title is not None:
        if len(task_update.title) < 1 or len(task_update.title) > 255:
            raise HTTPException(status_code=400, detail="Title must be between 1 and 255 characters")

    if task_update.description is not None and len(task_update.description) > 1000:
        raise HTTPException(status_code=400, detail="Description must be 1000 characters or less")

    # Update fields that were provided
    if task_update.title is not None:
        db_task.title = task_update.title
    if task_update.description is not None:
        db_task.description = task_update.description
    if task_update.completed is not None:
        db_task.completed = task_update.completed

    db_task.updated_at = datetime.utcnow()

    session.add(db_task)
    session.commit()
    session.refresh(db_task)

    return TaskResponse.model_validate(db_task)

@tasks_router.patch("/{task_id}/complete", response_model=TaskResponse)
def toggle_task_completion(
    task_id: int,
    task_toggle: TaskToggle,
    current_user_id: str = Depends(get_current_user_id),
    session: Session = Depends(get_session)
):
    # Get task and verify ownership
    db_task = session.get(Task, task_id)

    if not db_task:
        raise HTTPException(status_code=404, detail="Task not found")

    if db_task.user_id != current_user_id:
        raise HTTPException(status_code=403, detail="Not authorized to update this task")

    # Toggle completion status
    db_task.completed = task_toggle.completed
    db_task.updated_at = datetime.utcnow()

    session.add(db_task)
    session.commit()
    session.refresh(db_task)

    return TaskResponse.model_validate(db_task)

@tasks_router.delete("/{task_id}")
def delete_task(
    task_id: int,
    current_user_id: str = Depends(get_current_user_id),
    session: Session = Depends(get_session)
):
    # Get task and verify ownership
    db_task = session.get(Task, task_id)

    if not db_task:
        raise HTTPException(status_code=404, detail="Task not found")

    if db_task.user_id != current_user_id:
        raise HTTPException(status_code=403, detail="Not authorized to delete this task")

    session.delete(db_task)
    session.commit()

    return {"success": True}