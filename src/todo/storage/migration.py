"""Migration logic from legacy format for the Todo CLI application.

This module provides functionality to migrate data from the old JSON format
to the new database format.
"""

import json
import os
from pathlib import Path
from typing import List, Dict, Any
from todo.models.database import get_db_context
from src.models.database import DatabaseStorage


def migrate_from_json_to_db(json_path: str = "todos.json", db_path: str = "todo.db") -> bool:
    """Migrate tasks from the legacy JSON file to the database.

    Args:
        json_path: Path to the legacy JSON file
        db_path: Path to the SQLite database file

    Returns:
        True if migration was successful, False otherwise
    """
    try:
        # Check if the JSON file exists
        if not os.path.exists(json_path):
            print(f"Legacy file {json_path} not found. No migration needed.")
            return True

        # Check if database already has tasks (migration already done)
        with get_db_context() as db:
            storage = DatabaseStorage(db)
            existing_tasks_count = storage.get_all_tasks_count()
            if existing_tasks_count > 0:
                print("Tasks already exist in database. Migration appears to be completed.")
                return True

        # Read tasks from the legacy JSON file
        json_data = safe_read_from_file(json_path)
        if not json_data or not isinstance(json_data, list):
            print(f"Warning: No valid task data found in {json_path}")
            return False

        # Process each task and add to the database
        with get_db_context() as db:
            storage = DatabaseStorage(db)

            migrated_count = 0
            for task_data in json_data:
                if _migrate_single_task(task_data, storage):
                    migrated_count += 1

            print(f"Migration completed: {migrated_count} tasks migrated from {json_path}")

            # Create a backup of the original file
            backup_path = f"{json_path}.migrated"
            os.rename(json_path, backup_path)
            print(f"Original file backed up to: {backup_path}")

            return True
    except Exception as e:
        print(f"Error during migration: {str(e)}")
        return False


def _migrate_single_task(task_data: Dict[str, Any], storage: DatabaseStorage) -> bool:
    """Migrate a single task from JSON format to database format.

    Args:
        task_data: Dictionary containing task data from JSON
        storage: Database storage instance

    Returns:
        True if migration was successful, False otherwise
    """
    try:
        # Extract fields from the JSON task data
        title = task_data.get("title", "")
        description = task_data.get("description", "")
        status = task_data.get("status", "incomplete")
        # Convert old status format if needed
        if status in ["done", "completed"]:
            status = "complete"
        elif status in ["todo", "pending"]:
            status = "incomplete"

        # Create the task in the database
        db_task = storage.create_task(
            title=title,
            description=description,
            status=status
        )

        return db_task is not None
    except Exception as e:
        print(f"Error migrating task: {str(e)}")
        return False


def needs_migration(json_path: str = "todos.json", db_path: str = "todo.db") -> bool:
    """Check if migration is needed.

    Migration is needed if:
    1. The legacy JSON file exists
    2. The database file doesn't exist or is empty
    3. The JSON file has content

    Args:
        json_path: Path to the legacy JSON file
        db_path: Path to the SQLite database file

    Returns:
        True if migration is needed, False otherwise
    """
    # Check if legacy file exists
    if not os.path.exists(json_path):
        return False

    # Check if the migrated backup exists (migration already done)
    migrated_backup = f"{json_path}.migrated"
    if os.path.exists(migrated_backup):
        # Migration has already been done
        return False

    # Check if database exists and has tasks
    if os.path.exists(db_path):
        # If database exists, check if it has tasks
        with get_db_context() as db:
            storage = DatabaseStorage(db)
            existing_tasks_count = storage.get_all_tasks_count()
            # If there are already tasks in the database, no migration needed
            if existing_tasks_count > 0:
                return False

    # Check if the JSON file has content
    try:
        with open(json_path, 'r', encoding='utf-8') as f:
            content = f.read().strip()
            if not content:
                return False
            # Try to parse as JSON to ensure it's valid
            json.loads(content)
            return True
    except (json.JSONDecodeError, IOError):
        return False
