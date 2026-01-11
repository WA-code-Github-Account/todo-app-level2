"""Standalone web interface for the Todo application using FastAPI."""
from fastapi import FastAPI, Request, Form, Depends
from fastapi.responses import HTMLResponse, RedirectResponse
from fastapi.templating import Jinja2Templates
from fastapi.staticfiles import StaticFiles
from sqlalchemy import create_engine, Column, Integer, String, DateTime
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker, Session
from datetime import datetime
from typing import List, Optional
import os
from pathlib import Path


# Database configuration - same as the original app
DATABASE_URL = f"sqlite:///{Path.cwd() / 'todo.db'}"

# Create engine
engine = create_engine(DATABASE_URL, echo=False)

# Create session factory
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

# Base class for models
Base = declarative_base()


class Task(Base):
    """Task entity representing a single todo item."""
    __tablename__ = "tasks"

    id = Column(Integer, primary_key=True, index=True, autoincrement=True)
    title = Column(String(255), nullable=False)
    description = Column(String(1000), nullable=True)
    status = Column(String(20), nullable=False, default="incomplete")
    created_at = Column(DateTime, nullable=False, default=datetime.utcnow)

    def to_dict(self):
        """Convert the task to a dictionary representation."""
        return {
            "id": self.id,
            "title": self.title,
            "description": self.description,
            "status": self.status,
            "created_at": self.created_at
        }


# Create tables
Base.metadata.create_all(bind=engine)


app = FastAPI(title="Todo Web App")

# Mount static files
app.mount("/static", StaticFiles(directory="web/static"), name="static")

# Initialize templates
templates = Jinja2Templates(directory="web/templates")


def get_db():
    """Dependency function to get database session."""
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


@app.get("/", response_class=HTMLResponse)
async def read_root(request: Request, db: Session = Depends(get_db)):
    """Display the main page with all tasks."""
    tasks = db.query(Task).order_by(Task.created_at.desc()).all()
    return templates.TemplateResponse("index.html", {
        "request": request,
        "tasks": tasks
    })


@app.get("/tasks", response_class=HTMLResponse)
async def list_tasks(request: Request, status: str = None, db: Session = Depends(get_db)):
    """List tasks with optional status filter."""
    query = db.query(Task)
    if status:
        query = query.filter(Task.status == status)
    tasks = query.order_by(Task.created_at.desc()).all()
    return templates.TemplateResponse("index.html", {
        "request": request,
        "tasks": tasks,
        "filter_status": status
    })


@app.post("/tasks", response_class=RedirectResponse)
async def create_task(
    title: str = Form(...),
    description: str = Form(""),
    db: Session = Depends(get_db)
):
    """Create a new task."""
    db_task = Task(title=title, description=description, status="incomplete")
    db.add(db_task)
    db.commit()
    db.refresh(db_task)
    return RedirectResponse(url="/", status_code=303)


@app.post("/tasks/{task_id}", response_class=RedirectResponse)
async def update_task(
    task_id: int,
    title: str = Form(None),
    description: str = Form(None),
    method: str = Form(None),  # To handle method override from forms
    db: Session = Depends(get_db)
):
    """Update or delete a task based on the method parameter."""
    db_task = db.query(Task).filter(Task.id == task_id).first()

    if not db_task:
        return RedirectResponse(url="/", status_code=303)

    if method == "PUT":
        if title is not None:
            db_task.title = title
        if description is not None:
            db_task.description = description
        db.commit()
    elif method == "DELETE":
        db.delete(db_task)
        db.commit()

    return RedirectResponse(url="/", status_code=303)


@app.post("/tasks/{task_id}/toggle", response_class=RedirectResponse)
async def toggle_task(task_id: int, db: Session = Depends(get_db)):
    """Toggle task status."""
    db_task = db.query(Task).filter(Task.id == task_id).first()

    if db_task:
        db_task.status = "complete" if db_task.status == "incomplete" else "incomplete"
        db.commit()

    return RedirectResponse(url="/", status_code=303)


if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)