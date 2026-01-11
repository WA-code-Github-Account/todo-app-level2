"""Storage package for the Todo CLI application.

This package contains storage implementations for persisting tasks.
Currently provides database storage with SQLite persistence.
"""

from todo.storage.database import TaskDatabaseStorage, storage

__all__ = ["TaskDatabaseStorage", "storage"]
