"""
Todo Service
Business logic for todo operations following all Phase I specifications
"""

from typing import Optional, Tuple
from models.task import Task
from storage.task_storage import TaskStorage


class TodoService:
    """
    Service class handling business logic for todo operations.
    Follows specifications from Phase I spec files.
    """

    def __init__(self, storage: TaskStorage):
        """
        Initialize service with storage.

        Args:
            storage: TaskStorage instance
        """
        self.storage = storage

    def add_task(self, title: str, description: str = "") -> Tuple[bool, str, Optional[Task]]:
        """
        Add a new task (phase-1.add-task.md).

        Args:
            title: Task title (required)
            description: Task description (optional)

        Returns:
            Tuple of (success, message, task)
        """
        try:
            task = Task(title, description)
            self.storage.add_task(task)

            success_msg = f"""Task successfully created:
ID: {task.id}
Title: {task.title}
Description: {task.description if task.description else "(No description)"}
Status: {task.get_status()}"""

            return True, success_msg, task

        except ValueError as e:
            return False, f"Error: {str(e)}", None

    def view_all_tasks(self) -> str:
        """
        View all tasks (phase-1.view-task.md).

        Returns:
            Formatted string of all tasks
        """
        if not self.storage.has_tasks():
            return "No tasks found. Add a task to get started!"

        tasks = self.storage.get_all_tasks()
        output = "=== All Tasks ===\n"
        for idx, task in enumerate(tasks, 1):
            output += f"{idx}. {task}\n"

        return output.rstrip()

    def view_task(self, task_id: int) -> Tuple[bool, str]:
        """
        View a single task by ID (phase-1.view-task.md).

        Args:
            task_id: ID of task to view

        Returns:
            Tuple of (success, message)
        """
        task = self.storage.get_task_by_id(task_id)

        if not task:
            return False, f"Error: Task with ID {task_id} not found"

        return True, task.get_details()

    def update_task(self, task_id: int, new_title: Optional[str] = None,
                   new_description: Optional[str] = None) -> Tuple[bool, str]:
        """
        Update task title and/or description (phase-1.update-task.md).

        Args:
            task_id: ID of task to update
            new_title: New title (None to skip)
            new_description: New description (None to skip)

        Returns:
            Tuple of (success, message)
        """
        task = self.storage.get_task_by_id(task_id)

        if not task:
            return False, f"Error: Task with ID {task_id} not found"

        changes_made = False

        # Update title if provided
        if new_title is not None:
            try:
                task.update_title(new_title)
                changes_made = True
            except ValueError as e:
                return False, f"Error: {str(e)}"

        # Update description if provided
        if new_description is not None:
            task.update_description(new_description)
            changes_made = True

        if not changes_made:
            return True, "No changes made"

        success_msg = f"""Task updated successfully:
ID: {task.id}
Title: {task.title}
Description: {task.description if task.description else "(No description)"}
Status: {task.get_status()}"""

        return True, success_msg

    def delete_task(self, task_id: int) -> Tuple[bool, str, Optional[Task]]:
        """
        Delete a task by ID (phase-1.delete-task.md).

        Args:
            task_id: ID of task to delete

        Returns:
            Tuple of (success, message, deleted_task)
        """
        task = self.storage.delete_task(task_id)

        if not task:
            return False, f"Error: Task with ID {task_id} not found", None

        success_msg = f"""Task deleted successfully!
Deleted task:
ID: {task.id}
Title: {task.title}"""

        return True, success_msg, task

    def toggle_task_completion(self, task_id: int) -> Tuple[bool, str]:
        """
        Toggle task completion status (phase-1.mark-complete.md).

        Args:
            task_id: ID of task to toggle

        Returns:
            Tuple of (success, message)
        """
        task = self.storage.get_task_by_id(task_id)

        if not task:
            return False, f"Error: Task with ID {task_id} not found"

        task.toggle_completion()

        action = "marked as complete" if task.completed else "marked as incomplete"
        success_msg = f"""Task {action}!
ID: {task.id}
Title: {task.title}
Status: {task.get_status()}"""

        return True, success_msg
