"""
Command-line interface for the todo console app.
"""
import sys
from typing import List
from .todo import TodoList


class TodoCLI:
    """
    Command-line interface for interacting with the todo list.
    """
    def __init__(self):
        self.todo_list = TodoList()

    def run(self):
        """
        Run the main CLI loop.
        """
        print("Welcome to the Todo Console App!")
        print("Available commands: add, list, complete, update, delete, help, quit")
        print("Type 'help' for more information on each command.\n")

        while True:
            try:
                command = input("todo> ").strip().split()
                if not command:
                    continue

                cmd = command[0].lower()
                args = command[1:]

                if cmd == 'quit' or cmd == 'exit':
                    print("Goodbye!")
                    break
                elif cmd == 'help':
                    self.handle_help()
                elif cmd == 'add':
                    self.handle_add(args)
                elif cmd == 'list':
                    self.handle_list()
                elif cmd == 'complete':
                    self.handle_complete(args)
                elif cmd == 'update':
                    self.handle_update(args)
                elif cmd == 'delete':
                    self.handle_delete(args)
                else:
                    print(f"Unknown command: {cmd}. Type 'help' for available commands.")
            except KeyboardInterrupt:
                print("\nGoodbye!")
                break
            except EOFError:
                print("\nGoodbye!")
                break

    def handle_add(self, args: List[str]):
        """
        Handle the add command to add a new todo.

        Args:
            args: List of arguments for the add command (should contain the title)
        """
        if len(args) < 1:
            print("Usage: add <title>")
            return

        title = " ".join(args)
        try:
            todo = self.todo_list.add_todo(title)
            print(f"Added todo: {todo}")
        except ValueError as e:
            print(f"Error: {e}")

    def handle_list(self):
        """
        Handle the list command to display all todos.
        """
        todos = self.todo_list.list_all()
        if not todos:
            print("No todos found.")
            return

        print(f"Found {len(todos)} todo(s):")
        for todo in todos:
            print(f"  {todo}")

    def handle_complete(self, args: List[str]):
        """
        Handle the complete command to mark a todo as complete.

        Args:
            args: List of arguments for the complete command (should contain the todo ID)
        """
        if len(args) != 1:
            print("Usage: complete <id>")
            return

        todo_id = args[0]
        success = self.todo_list.mark_complete(todo_id)
        if success:
            print(f"Marked todo {todo_id[:8]} as complete.")
        else:
            print(f"Todo with ID {todo_id} not found.")

    def handle_update(self, args: List[str]):
        """
        Handle the update command to update a todo's title.

        Args:
            args: List of arguments for the update command (should contain the todo ID and new title)
        """
        if len(args) < 2:
            print("Usage: update <id> <new_title>")
            return

        todo_id = args[0]
        new_title = " ".join(args[1:])
        try:
            success = self.todo_list.update_title(todo_id, new_title)
            if success:
                print(f"Updated todo {todo_id[:8]} with new title: {new_title}")
            else:
                print(f"Todo with ID {todo_id} not found.")
        except ValueError as e:
            print(f"Error: {e}")

    def handle_delete(self, args: List[str]):
        """
        Handle the delete command to delete a todo.

        Args:
            args: List of arguments for the delete command (should contain the todo ID)
        """
        if len(args) != 1:
            print("Usage: delete <id>")
            return

        todo_id = args[0]
        success = self.todo_list.delete_todo(todo_id)
        if success:
            print(f"Deleted todo {todo_id[:8]}.")
        else:
            print(f"Todo with ID {todo_id} not found.")

    def handle_help(self):
        """
        Handle the help command to display available commands.
        """
        help_text = """
Available commands:
  add <title>     - Add a new todo with the given title
  list            - List all todos
  complete <id>   - Mark a todo as complete by its ID
  update <id> <new_title> - Update a todo's title by its ID
  delete <id>     - Delete a todo by its ID
  help            - Show this help message
  quit/exit       - Exit the application

Examples:
  add Buy groceries
  list
  complete abc123def
  update abc123def Buy weekly groceries
  delete abc123def
        """
        print(help_text)