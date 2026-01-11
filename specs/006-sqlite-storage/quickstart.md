# Quickstart Guide: SQLite Persistent Storage

## Overview
This guide provides instructions for getting started with the new SQLite persistent storage feature for the Todo CLI application.

## Prerequisites
- Python 3.13 or higher
- UV package manager
- The todo application installed with the new SQLite storage feature

## Setup
1. Ensure you have the latest version of the todo application with SQLite support
2. The first time you run any todo command, the database file (todo.db) will be automatically created in the project root directory

## Usage
All existing CLI commands continue to work exactly as before:

### Adding Tasks
```bash
todo add "Task title"
todo add "Task title" -d "Task description"
```

### Listing Tasks
```bash
todo list
todo list -s complete      # Show only completed tasks
todo list -s incomplete    # Show only incomplete tasks
```

### Updating Tasks
```bash
todo update 1 -t "New title"
todo update 1 -d "New description"
todo update 1 -t "New title" -d "New description"
```

### Deleting Tasks
```bash
todo delete 1        # With confirmation prompt
todo delete 1 -f     # Force delete without confirmation
```

### Toggling Task Status
```bash
todo toggle 1    # Toggle status of task 1
```

## Database Migration
If you have existing tasks in the old format (todos.json), they will be automatically migrated to the SQLite database the first time you run the application with the new version.

## Troubleshooting
- If you encounter database connection errors, check that the todo.db file has proper read/write permissions
- If the database file becomes corrupted, you may need to recreate it (note: this will result in data loss)
- For performance issues with large numbers of tasks, consider periodically cleaning up completed tasks