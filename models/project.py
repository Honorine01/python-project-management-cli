class Project:
    """Represents a project in the project management system."""

    def __init__(self, title, description, due_date):
        self._title = title
        self._description = description
        self._due_date = due_date
        self.tasks = []

    @property
    def title(self):
        return self._title

    @title.setter
    def title(self, value):
        if not value:
            raise ValueError("Project title cannot be empty.")
        self._title = value

    @property
    def description(self):
        return self._description

    @description.setter
    def description(self, value):
        if not value:
            raise ValueError("Project description cannot be empty.")
        self._description = value

    @property
    def due_date(self):
        return self._due_date

    @due_date.setter
    def due_date(self, value):
        if not value:
            raise ValueError("Due date cannot be empty.")
        self._due_date = value

    def add_task(self, task):
        """Add a task to this project."""
        self.tasks.append(task)

    def __str__(self):
        return f"Project: {self.title} | Due Date: {self.due_date}"