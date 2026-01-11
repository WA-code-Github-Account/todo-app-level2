"""Migration service for the Todo CLI application.

This module provides functionality to migrate data from the old JSON format
to the new database format.
"""

import json
import os
from pathlib import Path
from typing import List, Dict, Any
from todo.models.database import get_db_context
from todo.storage.database import DatabaseStorage
from todo.models.task import Task as DatabaseTask
from todo.utils.helpers import safe_read_from_file


class MigrationService:
    """Service to handle migration from legacy JSON format to database format."""
    
    def __init__(self, db_path: str = "todo.db", json_path: str = "todos.json"):
        """Initialize the migration service.
        
        Args:
            db_path: Path to the SQLite database file
            json_path: Path to the legacy JSON file
        """
        self.db_path = db_path
        self.json_path = json_path
    
    def needs_migration(self) -> bool:
        """Check if migration is needed.
        
        Migration is needed if:
        1. The legacy JSON file exists
        2. The database file doesn't exist or is empty
        3. The JSON file has content
        
        Returns:
            True if migration is needed, False otherwise
        """
        # Check if legacy file exists
        if not os.path.exists(self.json_path):
            return False
        
        # Check if database exists and has tasks
        if os.path.exists(self.db_path):
            # If database exists, check if it has tasks
            with get_db_context() as db:
                storage = DatabaseStorage(db)
                existing_tasks_count = storage.get_all_tasks_count()
                # If there are already tasks in the database, no migration needed
                if existing_tasks_count > 0:
                    return False
        
        # Check if the JSON file has content
        try:
            with open(self.json_path, 'r', encoding='utf-8') as f:
                content = f.read().strip()
                if not content:
                    return False
                # Try to parse as JSON to ensure it's valid
                json.loads(content)
                return True
        except (json.JSONDecodeError, IOError):
            return False
    
    def migrate_from_json(self) -> bool:
        """Migrate tasks from the legacy JSON file to the database.
        
        Returns:
            True if migration was successful, False otherwise
        """
        try:
            # Read tasks from the legacy JSON file
            json_data = safe_read_from_file(self.json_path)
            if not json_data or not isinstance(json_data, list):
                print(f"Warning: No valid task data found in {self.json_path}")
                return False
            
            # Process each task and add to the database
            with get_db_context() as db:
                storage = DatabaseStorage(db)
                
                migrated_count = 0
                for task_data in json_data:
                    if self._migrate_single_task(task_data, storage):
                        migrated_count += 1
                
                print(f"Migration completed: {migrated_count} tasks migrated from {self.json_path}")
                
                # Create a backup of the original file
                backup_path = f"{self.json_path}.migrated"
                os.rename(self.json_path, backup_path)
                print(f"Original file backed up to: {backup_path}")
                
                return True
        except Exception as e:
            print(f"Error during migration: {str(e)}")
            return False
    
    def _migrate_single_task(self, task_data: Dict[str, Any], storage: DatabaseStorage) -> bool:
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
    
    def run_migration_if_needed(self) -> bool:
        """Run migration if needed.
        
        Returns:
            True if migration was run or wasn't needed, False if migration failed
        """
        if not self.needs_migration():
            print("No migration needed.")
            return True
        
        print("Migration needed. Starting migration from legacy format...")
        success = self.migrate_from_json()
        
        if success:
            print("Migration completed successfully!")
        else:
            print("Migration failed!")
        
        return success