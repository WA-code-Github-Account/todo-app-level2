"""Database storage implementation for the Todo CLI application.

This module provides a SQLAlchemy-based storage backend for
managing tasks with persistent storage in a SQLite database.
"""

from typing import List, Optional
from todo.models import Task, TaskStatus
from todo.exceptions import TaskNotFoundError
from ..models.database import get_db_context


class TaskDatabaseStorage:
    """Database storage for task management using SQLAlchemy ORM.

    Provides CRUD operations for tasks using a database backend.
    Tasks are stored persistently between application runs.
    """

    def __init__(self):
        """Initialize the database storage."""
        pass

    def add(self, task: Task) -> Task:
        """Add a new task to storage.

        Args:
            task: The task to add.

        Returns:
            The added task.
        """
        with get_db_context() as db:
            storage = DatabaseStorage(db)
            db_task = storage.create_task(
                title=task.title,
                description=task.description,
                status=task.status,
                priority=task.priority,
                category=task.category,
                due_date=task.due_date
            )
            # Convert database task back to our Task model
            return Task(
                id=db_task.id,
                title=db_task.title,
                description=db_task.description,
                status=db_task.status,
                priority=db_task.priority,
                category=db_task.category,
                due_date=db_task.due_date,
                created_at=db_task.created_at,
                updated_at=db_task.updated_at
            )

    def get_all(self) -> List[Task]:
        """Retrieve all tasks from storage.

        Returns:
            List of all tasks, may be empty.
        """
        with get_db_context() as db:
            storage = DatabaseStorage(db)
            db_tasks = storage.get_tasks()
            # Convert database tasks back to our Task model
            return [
                Task(
                    id=db_task.id,
                    title=db_task.title,
                    description=db_task.description,
                    status=db_task.status,
                    priority=db_task.priority,
                    category=db_task.category,
                    due_date=db_task.due_date,
                    created_at=db_task.created_at,
                    updated_at=db_task.updated_at
                )
                for db_task in db_tasks
            ]

    def get_by_id(self, task_id: int) -> Optional[Task]:
        """Retrieve a task by its ID.

        Args:
            task_id: The unique identifier of the task.

        Returns:
            The task if found, None otherwise.
        """
        with get_db_context() as db:
            storage = DatabaseStorage(db)
            db_task = storage.get_task(task_id)
            if db_task:
                return Task(
                    id=db_task.id,
                    title=db_task.title,
                    description=db_task.description,
                    status=db_task.status,
                    priority=db_task.priority,
                    category=db_task.category,
                    due_date=db_task.due_date,
                    created_at=db_task.created_at,
                    updated_at=db_task.updated_at
                )
            return None

    def get_by_status(self, status: str) -> List[Task]:
        """Retrieve tasks filtered by status.

        Args:
            status: Filter value ('complete' or 'incomplete').

        Returns:
            List of tasks matching the status filter.

        Raises:
            ValueError: If status is not 'complete' or 'incomplete'.
        """
        if not TaskStatus.is_valid(status):
            raise ValueError(
                f"Invalid status '{status}'. Use 'complete' or 'incomplete'."
            )
        with get_db_context() as db:
            storage = DatabaseStorage(db)
            db_tasks = storage.get_tasks(status=status)
            # Convert database tasks back to our Task model
            return [
                Task(
                    id=db_task.id,
                    title=db_task.title,
                    description=db_task.description,
                    status=db_task.status,
                    priority=db_task.priority,
                    category=db_task.category,
                    due_date=db_task.due_date,
                    created_at=db_task.created_at,
                    updated_at=db_task.updated_at
                )
                for db_task in db_tasks
            ]

    def update(
        self,
        task_id: int,
        title: Optional[str] = None,
        description: Optional[str] = None,
    ) -> Task:
        """Update an existing task.

        Only the provided fields are updated; others remain unchanged.

        Args:
            task_id: The unique identifier of the task to update.
            title: New title (optional, None means no change).
            description: New description (optional, None means no change).

        Returns:
            The updated task.

        Raises:
            TaskNotFoundError: If no task exists with the given ID.
        """
        with get_db_context() as db:
            storage = DatabaseStorage(db)
            db_task = storage.update_task(
                task_id=task_id,
                title=title,
                description=description
            )
            if not db_task:
                raise TaskNotFoundError(task_id)

            return Task(
                id=db_task.id,
                title=db_task.title,
                description=db_task.description,
                status=db_task.status,
                priority=db_task.priority,
                category=db_task.category,
                due_date=db_task.due_date,
                created_at=db_task.created_at,
                updated_at=db_task.updated_at
            )

    def delete(self, task_id: int) -> bool:
        """Delete a task from storage.

        Args:
            task_id: The unique identifier of the task to delete.

        Returns:
            True if the task was deleted successfully.

        Raises:
            TaskNotFoundError: If no task exists with the given ID.
        """
        with get_db_context() as db:
            storage = DatabaseStorage(db)
            success = storage.delete_task(task_id)
            if not success:
                raise TaskNotFoundError(task_id)
            return success

    def toggle_status(self, task_id: int) -> Task:
        """Toggle a task's status between complete and incomplete.

        Args:
            task_id: The unique identifier of the task.

        Returns:
            The updated task with toggled status.

        Raises:
            TaskNotFoundError: If no task exists with the given ID.
        """
        with get_db_context() as db:
            storage = DatabaseStorage(db)
            db_task = storage.toggle_task_status(task_id)
            if not db_task:
                raise TaskNotFoundError(task_id)

            return Task(
                id=db_task.id,
                title=db_task.title,
                description=db_task.description,
                status=db_task.status,
                priority=db_task.priority,
                category=db_task.category,
                due_date=db_task.due_date,
                created_at=db_task.created_at,
                updated_at=db_task.updated_at
            )

    def clear(self) -> None:
        """Remove all tasks from storage.

        Primarily useful for testing purposes.
        """
        # This would require a method to delete all tasks, which we don't have yet
        # For now, we'll just raise an exception as this is primarily for testing
        raise NotImplementedError("Clear method not implemented for database storage")


# Module-level storage instance for use throughout the application
storage = TaskDatabaseStorage()
