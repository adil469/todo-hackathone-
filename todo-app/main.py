"""
Entry point for the Todo Console App.
"""
from src.cli import TodoCLI


def main():
    """
    Main entry point for the application.
    """
    cli = TodoCLI()
    cli.run()


if __name__ == "__main__":
    main()
