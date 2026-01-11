"""Utility functions and helpers for the Todo CLI application."""
from typing import Any, Dict, List
import json
import os
from pathlib import Path


def safe_write_to_file(data: Any, file_path: str, encoding: str = 'utf-8') -> bool:
    """
    Safely write data to a file with backup.
    
    Args:
        data: Data to write (will be converted to JSON if it's not a string)
        file_path: Path to the file to write to
        encoding: File encoding (default: utf-8)
    
    Returns:
        bool: True if successful, False otherwise
    """
    try:
        # Convert data to JSON if it's not already a string
        content = data if isinstance(data, str) else json.dumps(data, indent=2, default=str)
        
        # Create backup if file exists
        file_path_obj = Path(file_path)
        if file_path_obj.exists():
            backup_path = f"{file_path}.backup"
            file_path_obj.rename(backup_path)
        
        # Write new content
        with open(file_path, 'w', encoding=encoding) as f:
            f.write(content)
        
        return True
    except Exception as e:
        print(f"Error writing to file {file_path}: {str(e)}")
        # Try to restore from backup if it exists
        backup_path = f"{file_path}.backup"
        if os.path.exists(backup_path):
            os.rename(backup_path, file_path)
        return False


def safe_read_from_file(file_path: str, encoding: str = 'utf-8'):
    """
    Safely read data from a file.
    
    Args:
        file_path: Path to the file to read from
        encoding: File encoding (default: utf-8)
    
    Returns:
        File content or None if error occurred
    """
    try:
        with open(file_path, 'r', encoding=encoding) as f:
            content = f.read()
        return json.loads(content) if file_path.endswith('.json') else content
    except Exception as e:
        print(f"Error reading from file {file_path}: {str(e)}")
        return None


def format_user_error(error: Exception) -> str:
    """
    Format database errors into user-friendly messages.
    
    Args:
        error: The exception that occurred
        
    Returns:
        A user-friendly error message
    """
    error_msg = str(error).lower()
    
    if "database" in error_msg or "connection" in error_msg:
        return "Unable to connect to the database. Please check that the database file is accessible."
    elif "permission" in error_msg:
        return "Permission denied. Please check that you have the necessary permissions to access the database."
    elif "disk" in error_msg or "space" in error_msg:
        return "Insufficient disk space. Please free up some space and try again."
    elif "corrupt" in error_msg or "malformed" in error_msg:
        return "Database file appears to be corrupted. Please restore from a backup or recreate the database."
    else:
        return f"An error occurred: {str(error)}. Please try again or contact support if the issue persists."


def validate_task_data(title: str = None, status: str = None, priority: str = None) -> List[str]:
    """
    Validate task data and return a list of validation errors.
    
    Args:
        title: Task title to validate
        status: Task status to validate
        priority: Task priority to validate
    
    Returns:
        List of validation error messages
    """
    errors = []
    
    if title is not None:
        if not title or not title.strip():
            errors.append("Task title cannot be empty")
        elif len(title.strip()) > 255:
            errors.append("Task title cannot exceed 255 characters")
    
    if status is not None:
        if status not in ["incomplete", "complete"]:
            errors.append("Status must be 'incomplete' or 'complete'")
    
    if priority is not None:
        if priority not in ["low", "medium", "high"]:
            errors.append("Priority must be 'low', 'medium', or 'high'")
    
    return errors