# Todo Web Application

A simple, fast, persistent web-based todo application built with Python, FastAPI, and SQLAlchemy.

## Features

- **Add Task** - Create new tasks with title and optional description
- **List Tasks** - View all tasks with status filtering
- **Update Task** - Modify task title or description
- **Delete Task** - Remove tasks with confirmation
- **Toggle Status** - Mark tasks complete or incomplete
- **Persistent Storage** - All tasks are saved to a SQLite database (todo.db)
- **Responsive Web Interface** - Clean, modern UI that works on all devices
- **Interactive API Docs** - Built-in API documentation at /docs

## Technologies Used

- **Python 3.13+** - Modern Python with latest features
- **FastAPI** - High-performance web framework with automatic API documentation
- **SQLAlchemy** - ORM for database operations
- **SQLite** - Local database for persistent storage
- **Jinja2** - Template engine for HTML rendering
- **Bootstrap** - Responsive CSS framework

## Local Development

### Prerequisites

- Python 3.13 or higher

### Installation

1. Clone the repository:
   ```bash
   git clone https://github.com/WA-code-Github-Account/todo-app-level2.git
   cd todo-app-level2
   ```

2. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

3. Run the application:
   ```bash
   cd web
   uvicorn main:app --reload --host 0.0.0.0 --port 8000
   ```

4. Access the application:
   - Main app: http://127.0.0.1:8000
   - Interactive API docs: http://127.0.0.1:8000/docs
   - Alternative API docs: http://127.0.0.1:8000/redoc

## Deployment

This application is configured for deployment on PythonAnywhere:

1. Create an account at https://www.pythonanywhere.com/
2. Fork this repository or upload the code
3. Create a new web app using Manual Configuration (for any Python version)
4. Set up a virtual environment and install dependencies from requirements.txt
5. Configure the WSGI file to point to your FastAPI application

## Project Structure

```
todo/
├── requirements.txt      # Python dependencies
├── render.yaml          # Render deployment configuration
├── web/                 # Web application directory
│   ├── main.py          # FastAPI application entry point
│   ├── templates/       # HTML templates
│   │   └── index.html
│   └── static/          # Static files (CSS, JS)
│       └── style.css
├── src/                 # CLI application source (optional)
├── todo.db              # SQLite database file (created automatically)
└── README.md
```

## API Endpoints

- `GET /` - Main page with all tasks
- `GET /tasks` - List tasks with optional status filter
- `POST /tasks` - Create a new task
- `POST /tasks/{task_id}` - Update or delete a task
- `POST /tasks/{task_id}/toggle` - Toggle task status
- `GET /docs` - Interactive API documentation
- `GET /redoc` - Alternative API documentation

## Database Setup

The application automatically creates and manages the SQLite database file `todo.db` in the web directory. The database is created on first run and will persist between application sessions.

## License

MIT License - see LICENSE file for details.