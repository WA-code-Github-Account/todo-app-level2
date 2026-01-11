"""Database setup and session management for the Todo CLI application."""
from sqlalchemy import create_engine
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker
from contextlib import contextmanager
from typing import List, Optional
import os
from pathlib import Path

from .task import Task


# Database configuration
DATABASE_URL = f"sqlite:///{Path.cwd() / 'todo.db'}"

# Create engine
engine = create_engine(DATABASE_URL, echo=False)  # Set echo=True for SQL debugging

# Create session factory
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

# Base class for models
Base = declarative_base()


def get_db():
    """Dependency function for FastAPI-style dependency injection."""
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


@contextmanager
def get_db_context():
    """Context manager for database sessions."""
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


def init_db():
    """Initialize the database by creating all tables."""
    Base.metadata.create_all(bind=engine)


def reset_db():
    """Reset the database by dropping and recreating all tables."""
    Base.metadata.drop_all(bind=engine)
    Base.metadata.create_all(bind=engine)


class DatabaseStorage:
    """Database storage for task management using SQLAlchemy ORM."""
    
    def __init__(self, db_session):
        """Initialize the database storage with a session.
        
        Args:
            db_session: SQLAlchemy session instance.
        """
        self.db = db_session
    
    def create_task(self, title: str, description: str = "", status: str = "incomplete",
                    priority: str = "medium", category: str = None) -> Optional[Task]:
        """Create a new task in the database.
        
        Args:
            title: Task title (required).
            description: Optional task description.
            status: Task status ('incomplete' or 'complete').
            priority: Task priority.
            category: Optional task category.
        
        Returns:
            The created Task instance or None if failed.
        """
        try:
            db_task = Task(
                title=title,
                description=description,
                status=status,
                priority=priority,
                category=category
            )
            self.db.add(db_task)
            self.db.commit()
            self.db.refresh(db_task)
            return db_task
        except Exception:
            self.db.rollback()
            return None
    
    def get_tasks(self, status: str = None) -> List[Task]:
        """Get all tasks, optionally filtered by status.
        
        Args:
            status: Optional status filter ('complete' or 'incomplete').
        
        Returns:
            List of Task instances.
        """
        query = self.db.query(Task)
        if status:
            query = query.filter(Task.status == status)
        return query.order_by(Task.created_at.desc()).all()
    
    def get_task(self, task_id: int) -> Optional[Task]:
        """Get a task by its ID.
        
        Args:
            task_id: The task ID to look up.
        
        Returns:
            Task instance if found, None otherwise.
        """
        return self.db.query(Task).filter(Task.id == task_id).first()
    
    def get_all_tasks_count(self) -> int:
        """Get the total count of tasks in the database.
        
        Returns:
            Number of tasks in the database.
        """
        return self.db.query(Task).count()
    
    def update_task(self, task_id: int, title: str = None, description: str = None) -> Optional[Task]:
        """Update an existing task.
        
        Args:
            task_id: The task ID to update.
            title: New title (optional).
            description: New description (optional).
        
        Returns:
            Updated Task instance or None if not found.
        """
        try:
            db_task = self.get_task(task_id)
            if not db_task:
                return None
            
            if title is not None:
                db_task.title = title
            if description is not None:
                db_task.description = description
            
            self.db.commit()
            self.db.refresh(db_task)
            return db_task
        except Exception:
            self.db.rollback()
            return None
    
    def delete_task(self, task_id: int) -> bool:
        """Delete a task by its ID.
        
        Args:
            task_id: The task ID to delete.
        
        Returns:
            True if deleted, False if not found.
        """
        try:
            db_task = self.get_task(task_id)
            if not db_task:
                return False
            
            self.db.delete(db_task)
            self.db.commit()
            return True
        except Exception:
            self.db.rollback()
            return False
    
    def toggle_task_status(self, task_id: int) -> Optional[Task]:
        """Toggle a task's status between complete and incomplete.
        
        Args:
            task_id: The task ID to toggle.
        
        Returns:
            Updated Task instance or None if not found.
        """
        try:
            db_task = self.get_task(task_id)
            if not db_task:
                return None
            
            db_task.status = "complete" if db_task.status == "incomplete" else "incomplete"
            self.db.commit()
            self.db.refresh(db_task)
            return db_task
        except Exception:
            self.db.rollback()
            return None
