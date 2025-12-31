"""
Todo CLI
Command-line interface for the todo application
"""

from services.todo_service import TodoService


class TodoCLI:
    """
    Command-line interface for todo operations.
    Handles user input/output according to Phase I specifications.
    """

    def __init__(self, service: TodoService):
        """
        Initialize CLI with service.

        Args:
            service: TodoService instance
        """
        self.service = service

    def show_menu(self):
        """Display main menu."""
        print("\n" + "="*50)
        print("           TODO APP - PHASE I")
        print("="*50)
        print("1. Add Task")
        print("2. View All Tasks")
        print("3. View Task Details")
        print("4. Update Task")
        print("5. Delete Task")
        print("6. Mark Complete/Incomplete")
        print("7. Exit")
        print("="*50)

    def get_input(self, prompt: str) -> str:
        """Get user input with prompt."""
        return input(prompt).strip()

    def get_int_input(self, prompt: str) -> tuple[bool, int]:
        """
        Get integer input from user.

        Returns:
            Tuple of (success, value)
        """
        try:
            value = int(self.get_input(prompt))
            return True, value
        except ValueError:
            return False, 0

    def get_yes_no(self, prompt: str) -> bool:
        """Get yes/no confirmation from user."""
        response = self.get_input(prompt).lower()
        return response in ['y', 'yes']

    def add_task_interactive(self):
        """Interactive add task flow (phase-1.add-task.md)."""
        print("\n--- Add New Task ---")

        title = self.get_input("Enter task title: ")
        description = self.get_input("Enter task description (optional, press Enter to skip): ")

        success, message, _ = self.service.add_task(title, description)
        print("\n" + message)

    def view_all_tasks_interactive(self):
        """Interactive view all tasks (phase-1.view-task.md)."""
        print()
        message = self.service.view_all_tasks()
        print(message)

    def view_task_interactive(self):
        """Interactive view single task (phase-1.view-task.md)."""
        print("\n--- View Task Details ---")

        success, task_id = self.get_int_input("Enter task ID: ")

        if not success:
            print("\nError: Invalid ID format")
            return

        success, message = self.service.view_task(task_id)
        print("\n" + message)

    def update_task_interactive(self):
        """Interactive update task flow (phase-1.update-task.md)."""
        print("\n--- Update Task ---")

        success, task_id = self.get_int_input("Enter task ID: ")

        if not success:
            print("\nError: Invalid ID format")
            return

        # Check if task exists first
        exists, _ = self.service.view_task(task_id)
        if not exists:
            print(f"\nError: Task with ID {task_id} not found")
            return

        # Ask what to update
        update_title = self.get_yes_no("Update title? (y/n): ")
        update_description = self.get_yes_no("Update description? (y/n): ")

        new_title = None
        new_description = None

        if update_title:
            new_title = self.get_input("Enter new title: ")

        if update_description:
            new_description = self.get_input("Enter new description (or press Enter to clear): ")

        success, message = self.service.update_task(task_id, new_title, new_description)
        print("\n" + message)

    def delete_task_interactive(self):
        """Interactive delete task flow (phase-1.delete-task.md)."""
        print("\n--- Delete Task ---")

        success, task_id = self.get_int_input("Enter task ID: ")

        if not success:
            print("\nError: Invalid ID format")
            return

        # Show task details before deletion
        exists, task_details = self.service.view_task(task_id)
        if not exists:
            print(f"\nError: Task with ID {task_id} not found")
            return

        print("\n" + task_details)

        # Confirm deletion
        if not self.get_yes_no("\nAre you sure you want to delete this task? (y/n): "):
            print("\nDeletion cancelled.")
            return

        success, message, _ = self.service.delete_task(task_id)
        print("\n" + message)

    def toggle_completion_interactive(self):
        """Interactive toggle completion flow (phase-1.mark-complete.md)."""
        print("\n--- Mark Complete/Incomplete ---")

        success, task_id = self.get_int_input("Enter task ID: ")

        if not success:
            print("\nError: Invalid ID format")
            return

        success, message = self.service.toggle_task_completion(task_id)
        print("\n" + message)

    def run(self):
        """Main CLI loop."""
        print("\nWelcome to Todo App - Phase I")
        print("Spec-Driven Development Project")

        while True:
            self.show_menu()
            choice = self.get_input("\nEnter your choice (1-7): ")

            if choice == "1":
                self.add_task_interactive()
            elif choice == "2":
                self.view_all_tasks_interactive()
            elif choice == "3":
                self.view_task_interactive()
            elif choice == "4":
                self.update_task_interactive()
            elif choice == "5":
                self.delete_task_interactive()
            elif choice == "6":
                self.toggle_completion_interactive()
            elif choice == "7":
                print("\nThank you for using Todo App!")
                print("All data is stored in memory and will be lost on exit.")
                break
            else:
                print("\nInvalid choice! Please select 1-7.")
