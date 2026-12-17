class Task:
    """Represents an individual task within a project."""

    VALID_STATUSES = ("Pending", "In Progress", "Completed")

    def __init__(self, title, status="Pending", assigned_to=None):
        self.title = title
        self.status = status
        self.assigned_to = assigned_to

    @property
    def title(self):
        return self._title

    @title.setter
    def title(self, value):
        if not value:
            raise ValueError("Task title cannot be empty.")
        self._title = value

    @property
    def status(self):
        return self._status

    @status.setter
    def status(self, value):
        if value not in self.VALID_STATUSES:
            raise ValueError(
                "Status must be Pending, In Progress, or Completed."
            )
        self._status = value

    @property
    def assigned_to(self):
        return self._assigned_to

    @assigned_to.setter
    def assigned_to(self, value):
        self._assigned_to = value

    def mark_complete(self):
        """Change the task status to completed."""
        self.status = "Completed"

    def __str__(self):
        return f"Task: {self.title} | Status: {self.status}"