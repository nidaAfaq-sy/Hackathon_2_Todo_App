"""
Todo App - Phase I
Main entry point for the console-based todo application

This application follows Spec-Driven Development principles:
- All features defined in specs/ directory
- Implementation follows constitution.md rules
- Built by Claude Code (AI-assisted development)
"""

import sys
import os

# Add src directory to Python path
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from storage.task_storage import TaskStorage
from services.todo_service import TodoService
from cli.todo_cli import TodoCLI


def main():
    """
    Main application entry point.
    Initializes components and starts CLI.
    """
    # Initialize storage (in-memory)
    storage = TaskStorage()

    # Initialize service with storage
    service = TodoService(storage)

    # Initialize CLI with service
    cli = TodoCLI(service)

    # Run the application
    try:
        cli.run()
    except KeyboardInterrupt:
        print("\n\nApplication interrupted by user.")
        print("All data is stored in memory and will be lost.")
    except Exception as e:
        print(f"\n\nAn error occurred: {e}")
        print("Please report this issue if it persists.")


if __name__ == "__main__":
    main()
