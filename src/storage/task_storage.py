"""
Task Storage
In-memory storage for tasks according to phase-1.todo-core.md specification
"""

from typing import List, Optional
from models.task import Task


class TaskStorage:
    """
    In-memory storage for tasks.
    Data is stored in memory and will be lost when program exits.
    """

    def __init__(self):
        """Initialize empty task storage."""
        self._tasks: List[Task] = []

    def add_task(self, task: Task) -> None:
        """
        Add a task to storage.

        Args:
            task: Task instance to add
        """
        self._tasks.append(task)

    def get_all_tasks(self) -> List[Task]:
        """
        Get all tasks sorted by ID.

        Returns:
            List of all tasks
        """
        return sorted(self._tasks, key=lambda t: t.id)

    def get_task_by_id(self, task_id: int) -> Optional[Task]:
        """
        Get a task by its ID.

        Args:
            task_id: ID of the task to retrieve

        Returns:
            Task instance if found, None otherwise
        """
        for task in self._tasks:
            if task.id == task_id:
                return task
        return None

    def delete_task(self, task_id: int) -> Optional[Task]:
        """
        Delete a task by its ID.

        Args:
            task_id: ID of the task to delete

        Returns:
            Deleted task if found, None otherwise
        """
        task = self.get_task_by_id(task_id)
        if task:
            self._tasks.remove(task)
            return task
        return None

    def has_tasks(self) -> bool:
        """Check if storage has any tasks."""
        return len(self._tasks) > 0

    def count_tasks(self) -> int:
        """Get total number of tasks."""
        return len(self._tasks)
