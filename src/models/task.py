"""
Task Model
Defines the Task entity according to phase-1.todo-core.md specification
"""

class Task:
    """
    Task entity with the following fields:
    - id: unique integer (auto-generated)
    - title: required string (cannot be empty or only spaces)
    - description: optional string
    - completed: boolean (default False)
    """

    _id_counter = 1  # Class variable for auto-incrementing IDs

    def __init__(self, title: str, description: str = ""):
        """
        Create a new Task instance.

        Args:
            title: Task title (required, cannot be empty)
            description: Task description (optional)

        Raises:
            ValueError: If title is empty or contains only spaces
        """
        # Validate title
        if not title or not title.strip():
            raise ValueError("Title cannot be empty")

        # Assign auto-generated ID
        self.id = Task._id_counter
        Task._id_counter += 1

        # Store fields (trim whitespace from title)
        self.title = title.strip()
        self.description = description
        self.completed = False  # Default to incomplete

    def update_title(self, new_title: str):
        """
        Update task title.

        Args:
            new_title: New title for the task

        Raises:
            ValueError: If new_title is empty or contains only spaces
        """
        if not new_title or not new_title.strip():
            raise ValueError("Title cannot be empty")
        self.title = new_title.strip()

    def update_description(self, new_description: str):
        """Update task description."""
        self.description = new_description

    def toggle_completion(self):
        """Toggle task completion status."""
        self.completed = not self.completed

    def get_status(self) -> str:
        """Get human-readable status."""
        return "Completed" if self.completed else "Incomplete"

    def get_status_symbol(self) -> str:
        """Get status symbol for display."""
        return "X" if self.completed else " "

    def __str__(self) -> str:
        """String representation of task."""
        return f"[ID: {self.id}] [{self.get_status_symbol()}] {self.title} ({self.get_status()})"

    def get_details(self) -> str:
        """Get detailed string representation."""
        return f"""=== Task Details ===
ID: {self.id}
Title: {self.title}
Description: {self.description if self.description else "(No description)"}
Status: {self.get_status()}"""
