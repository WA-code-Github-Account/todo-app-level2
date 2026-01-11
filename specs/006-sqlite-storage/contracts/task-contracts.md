# API Contracts: SQLite Persistent Storage

## Overview
This document defines the API contracts for the database operations in the Todo CLI application with SQLite persistent storage.

## Database Connection Contract
- The application will connect to a SQLite database file named `todo.db` in the project root
- Connection will use SQLAlchemy ORM with appropriate session management
- All database operations will be wrapped in transactions where appropriate

## Task Entity Contract

### Create Task
- **Method**: INSERT INTO tasks
- **Required Fields**: title, created_at, updated_at
- **Default Values**: 
  - status: "incomplete"
  - priority: "medium"
  - created_at: current timestamp
  - updated_at: current timestamp
- **Validation**: Title must not be empty
- **Return**: The created task with all fields populated

### Read Tasks (List)
- **Method**: SELECT FROM tasks
- **Filters**: 
  - By status (incomplete/complete)
  - By category
  - By priority
- **Return**: Array of task objects with all fields

### Read Single Task
- **Method**: SELECT FROM tasks WHERE id = ?
- **Parameter**: Task ID
- **Return**: Single task object with all fields or null if not found

### Update Task
- **Method**: UPDATE tasks SET ... WHERE id = ?
- **Parameters**: Task ID and fields to update
- **Validation**: At least one field must be provided for update
- **Side Effect**: updated_at field is automatically updated to current timestamp
- **Return**: Updated task object with all fields

### Delete Task
- **Method**: DELETE FROM tasks WHERE id = ?
- **Parameter**: Task ID
- **Return**: Boolean indicating success

### Toggle Task Status
- **Method**: UPDATE tasks SET status = ?, updated_at = ? WHERE id = ?
- **Parameter**: Task ID
- **Side Effect**: Toggles status between "incomplete" and "complete", updates timestamp
- **Return**: Updated task object with all fields

## Migration Contract
- **Method**: Check for existence of todos.json and todo.db
- **Logic**: If todos.json exists and todo.db is new/empty, migrate all tasks from JSON to database
- **Validation**: Ensure all migrated tasks maintain their original properties
- **Side Effect**: After successful migration, optionally backup or remove the old todos.json file

## Error Handling Contract
- All database errors will be caught and wrapped in application-specific exceptions
- User-friendly error messages will be provided for common failure scenarios
- Database connection errors will be communicated clearly to the user
- Invalid input will be validated before attempting database operations