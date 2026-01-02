"""
Todo data model and TodoList manager for the console todo app.
"""
from typing import List, Optional
import uuid
from datetime import datetime


class Todo:
    """
    Represents a single todo item with id, title, and completion status.
    """
    def __init__(self, title: str, todo_id: Optional[str] = None):
        self.id = todo_id if todo_id else str(uuid.uuid4())
        self.title = title
        self.completed = False
        self.created_at = datetime.now()

    def __str__(self):
        status = "X" if self.completed else "O"
        return f"[{status}] {self.id[:8]}: {self.title}"

    def to_dict(self):
        """Convert todo to dictionary representation."""
        return {
            "id": self.id,
            "title": self.title,
            "completed": self.completed,
            "created_at": self.created_at.isoformat()
        }


class TodoList:
    """
    Manages the collection of todos in memory.
    """
    def __init__(self):
        self.todos: List[Todo] = []

    def add_todo(self, title: str) -> Todo:
        """
        Add a new todo with the given title.

        Args:
            title: The title of the new todo

        Returns:
            The newly created Todo object
        """
        if not title or not title.strip():
            raise ValueError("Todo title cannot be empty")

        todo = Todo(title.strip())
        self.todos.append(todo)
        return todo

    def list_all(self) -> List[Todo]:
        """
        Get all todos in the list.

        Returns:
            List of all Todo objects
        """
        return self.todos.copy()

    def mark_complete(self, todo_id: str) -> bool:
        """
        Mark a todo as complete by its ID.

        Args:
            todo_id: The ID of the todo to mark complete

        Returns:
            True if the todo was found and updated, False otherwise
        """
        for todo in self.todos:
            if todo.id == todo_id:
                todo.completed = True
                return True
        return False

    def update_title(self, todo_id: str, new_title: str) -> bool:
        """
        Update the title of a todo by its ID.

        Args:
            todo_id: The ID of the todo to update
            new_title: The new title for the todo

        Returns:
            True if the todo was found and updated, False otherwise
        """
        if not new_title or not new_title.strip():
            raise ValueError("Todo title cannot be empty")

        for todo in self.todos:
            if todo.id == todo_id:
                todo.title = new_title.strip()
                return True
        return False

    def delete_todo(self, todo_id: str) -> bool:
        """
        Delete a todo by its ID.

        Args:
            todo_id: The ID of the todo to delete

        Returns:
            True if the todo was found and deleted, False otherwise
        """
        for i, todo in enumerate(self.todos):
            if todo.id == todo_id:
                del self.todos[i]
                return True
        return False

    def find_by_id(self, todo_id: str) -> Optional[Todo]:
        """
        Find a todo by its ID.

        Args:
            todo_id: The ID of the todo to find

        Returns:
            The Todo object if found, None otherwise
        """
        for todo in self.todos:
            if todo.id == todo_id:
                return todo
        return None