class Person:
    """Represents a person in the system."""

    def __init__(self, name, email):
        self._name = name
        self._email = email

    @property
    def name(self):
        return self._name

    @name.setter
    def name(self, value):
        if not value:
            raise ValueError("Name cannot be empty.")
        self._name = value

    @property
    def email(self):
        return self._email

    @email.setter
    def email(self, value):
        if not value:
            raise ValueError("Email cannot be empty.")
        self._email = value


class User(Person):
    """Represents a user who can manage projects."""

    def __init__(self, name, email):
        super().__init__(name, email)
        self.projects = []

    def add_project(self, project):
        """Add a project to the user's project list."""
        self.projects.append(project)

    def __str__(self):
        return f"User: {self.name} | Email: {self.email}"