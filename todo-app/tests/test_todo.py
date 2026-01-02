"""
Unit tests for the todo functionality.
"""
import unittest
import sys
import os
sys.path.append(os.path.join(os.path.dirname(__file__), '..'))  # Add parent directory to path
from src.todo import Todo, TodoList


class TestTodo(unittest.TestCase):
    """
    Test cases for the Todo class.
    """
    def test_todo_creation(self):
        """Test creating a new Todo with title."""
        todo = Todo("Test task")
        self.assertIsNotNone(todo.id)
        self.assertEqual(todo.title, "Test task")
        self.assertFalse(todo.completed)

    def test_todo_creation_with_id(self):
        """Test creating a new Todo with a specific ID."""
        custom_id = "custom-id"
        todo = Todo("Test task", custom_id)
        self.assertEqual(todo.id, custom_id)
        self.assertEqual(todo.title, "Test task")
        self.assertFalse(todo.completed)


class TestTodoList(unittest.TestCase):
    """
    Test cases for the TodoList class.
    """
    def setUp(self):
        """Set up a fresh TodoList for each test."""
        self.todo_list = TodoList()

    def test_add_todo(self):
        """Test adding a new todo to the list."""
        result = self.todo_list.add_todo("Test task")
        self.assertEqual(len(self.todo_list.todos), 1)
        self.assertEqual(result.title, "Test task")
        self.assertFalse(result.completed)
        self.assertIsNotNone(result.id)

    def test_add_todo_empty_title(self):
        """Test adding a todo with empty title raises ValueError."""
        with self.assertRaises(ValueError):
            self.todo_list.add_todo("")

        with self.assertRaises(ValueError):
            self.todo_list.add_todo("   ")

    def test_list_all(self):
        """Test listing all todos."""
        self.todo_list.add_todo("First task")
        self.todo_list.add_todo("Second task")

        todos = self.todo_list.list_all()
        self.assertEqual(len(todos), 2)
        self.assertEqual(todos[0].title, "First task")
        self.assertEqual(todos[1].title, "Second task")

    def test_mark_complete(self):
        """Test marking a todo as complete."""
        todo = self.todo_list.add_todo("Test task")
        todo_id = todo.id

        result = self.todo_list.mark_complete(todo_id)
        self.assertTrue(result)
        self.assertTrue(todo.completed)

    def test_mark_complete_not_found(self):
        """Test marking a non-existent todo as complete."""
        result = self.todo_list.mark_complete("non-existent-id")
        self.assertFalse(result)

    def test_update_title(self):
        """Test updating a todo's title."""
        todo = self.todo_list.add_todo("Old title")
        todo_id = todo.id

        result = self.todo_list.update_title(todo_id, "New title")
        self.assertTrue(result)
        self.assertEqual(todo.title, "New title")

    def test_update_title_empty(self):
        """Test updating a todo's title with empty string raises ValueError."""
        todo = self.todo_list.add_todo("Old title")
        todo_id = todo.id

        with self.assertRaises(ValueError):
            self.todo_list.update_title(todo_id, "")

        with self.assertRaises(ValueError):
            self.todo_list.update_title(todo_id, "   ")

    def test_update_title_not_found(self):
        """Test updating a non-existent todo's title."""
        result = self.todo_list.update_title("non-existent-id", "New title")
        self.assertFalse(result)

    def test_delete_todo(self):
        """Test deleting a todo."""
        todo = self.todo_list.add_todo("Test task")
        todo_id = todo.id

        result = self.todo_list.delete_todo(todo_id)
        self.assertTrue(result)
        self.assertEqual(len(self.todo_list.todos), 0)

    def test_delete_todo_not_found(self):
        """Test deleting a non-existent todo."""
        result = self.todo_list.delete_todo("non-existent-id")
        self.assertFalse(result)

    def test_find_by_id(self):
        """Test finding a todo by its ID."""
        todo = self.todo_list.add_todo("Test task")
        todo_id = todo.id

        found_todo = self.todo_list.find_by_id(todo_id)
        self.assertIsNotNone(found_todo)
        self.assertEqual(found_todo.id, todo_id)
        self.assertEqual(found_todo.title, "Test task")

    def test_find_by_id_not_found(self):
        """Test finding a non-existent todo by ID."""
        found_todo = self.todo_list.find_by_id("non-existent-id")
        self.assertIsNone(found_todo)

    def test_list_all_empty(self):
        """Test listing all todos when the list is empty."""
        todos = self.todo_list.list_all()
        self.assertEqual(len(todos), 0)

    def test_list_all_with_items(self):
        """Test listing all todos when the list has items."""
        todo1 = self.todo_list.add_todo("First task")
        todo2 = self.todo_list.add_todo("Second task")

        todos = self.todo_list.list_all()

        self.assertEqual(len(todos), 2)
        self.assertEqual(todos[0].title, "First task")
        self.assertEqual(todos[1].title, "Second task")
        # Verify it returns a copy, not the original list
        self.assertIsNot(todos, self.todo_list.todos)

    def test_todo_str_representation(self):
        """Test the string representation of a todo."""
        todo = Todo("Test task")
        str_repr = str(todo)

        # Should contain the status, first 8 chars of ID, and title
        self.assertIn("O", str_repr)  # Uncompleted status
        self.assertIn(todo.id[:8], str_repr)
        self.assertIn("Test task", str_repr)

        # Mark as complete and test again
        todo.completed = True
        str_repr_complete = str(todo)
        self.assertIn("X", str_repr_complete)  # Completed status

    def test_todo_to_dict(self):
        """Test converting todo to dictionary."""
        todo = Todo("Test task")
        todo_dict = todo.to_dict()

        self.assertEqual(todo_dict["id"], todo.id)
        self.assertEqual(todo_dict["title"], "Test task")
        self.assertEqual(todo_dict["completed"], False)
        self.assertIn("created_at", todo_dict)


if __name__ == '__main__':
    unittest.main()