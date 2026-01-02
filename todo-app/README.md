# Todo Console App

A simple command-line todo application with in-memory storage that supports the five basic operations: Add, Delete, Update, View, and Mark Complete.

## Features

- Add new todos with unique IDs
- View all todos with their status
- Mark todos as complete
- Update todo titles
- Delete todos
- Interactive command-line interface

## Requirements

- Python 3.13+
- UV package manager

## Installation

1. Clone the repository
2. Navigate to the project directory
3. Install dependencies with UV:

```bash
uv sync
```

## Usage

Run the application:

```bash
python -m main
```

The application will start an interactive session with the following commands:

- `add <title>` - Add a new todo with the given title
- `list` - List all todos
- `complete <id>` - Mark a todo as complete by its ID
- `update <id> <new_title>` - Update a todo's title by its ID
- `delete <id>` - Delete a todo by its ID
- `help` - Show help information
- `quit` or `exit` - Exit the application

## Examples

```
todo> add Buy groceries
Added todo: [O] abc123de: Buy groceries

todo> list
Found 1 todo(s):
  [O] abc123de: Buy groceries

todo> complete abc123de
Marked todo abc123 as complete.

todo> list
Found 1 todo(s):
  [X] abc123de: Buy groceries

todo> quit
Goodbye!
```

## Project Structure

```
todo-app/
├── src/
│   ├── __init__.py
│   ├── todo.py          # Todo data model and TodoList manager
│   └── cli.py           # Command-line interface
├── tests/
│   ├── __init__.py
│   └── test_todo.py     # Unit tests for todo functionality
├── main.py              # Entry point
└── pyproject.toml       # Project configuration for UV
```