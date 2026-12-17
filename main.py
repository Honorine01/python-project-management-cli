import argparse
import json
from pathlib import Path

from rich.console import Console
from rich.table import Table

from models.user import User
from models.project import Project
from models.task import Task

console = Console()

# Locate the data directory
DATA_DIR = Path(__file__).parent / "data"

USERS_FILE = DATA_DIR / "users.json"
PROJECTS_FILE = DATA_DIR / "projects.json"
TASKS_FILE = DATA_DIR / "tasks.json"


def load_data(file_path):
    """Load information from a JSON file."""
    try:
        with open(file_path, "r") as file:
            return json.load(file)

    except (FileNotFoundError, json.JSONDecodeError):
        return []


def save_data(file_path, data):
    """Save information to a JSON file."""
    with open(file_path, "w") as file:
        json.dump(data, file, indent=4)


def main():
    parser = argparse.ArgumentParser(
        description="Project Management CLI Tool"
    )

    subparsers = parser.add_subparsers(
        dest="command",
        help="Available commands"
    )

    # Add user command
    add_user_parser = subparsers.add_parser(
        "add-user",
        help="Add a new user"
    )

    add_user_parser.add_argument("--name", required=True)
    add_user_parser.add_argument("--email", required=True)

    # List users command
    subparsers.add_parser(
        "list-users",
        help="Display all users"
    )

    # Add project command
    add_project_parser = subparsers.add_parser(
        "add-project",
        help="Add a new project"
    )

    add_project_parser.add_argument("--user", required=True)
    add_project_parser.add_argument("--title", required=True)
    add_project_parser.add_argument("--description", required=True)
    add_project_parser.add_argument("--due-date", required=True)

    # List projects command
    subparsers.add_parser(
        "list-projects",
        help="Display all projects"
    )

    # Add task command
    add_task_parser = subparsers.add_parser(
        "add-task",
        help="Add a task to a project"
    )

    add_task_parser.add_argument("--project", required=True)
    add_task_parser.add_argument("--title", required=True)
    add_task_parser.add_argument("--assigned-to", required=True)

    # List tasks command
    subparsers.add_parser(
        "list-tasks",
        help="Display all tasks"
    )

    # Complete task command
    complete_task_parser = subparsers.add_parser(
        "complete-task",
        help="Mark a task as completed"
    )

    complete_task_parser.add_argument("--project", required=True)
    complete_task_parser.add_argument("--title", required=True)

    args = parser.parse_args()

    # Load existing information
    users = load_data(USERS_FILE)
    projects = load_data(PROJECTS_FILE)
    tasks = load_data(TASKS_FILE)

    if args.command == "add-user":

        user = User(args.name, args.email)

        user_data = {
            "name": user.name,
            "email": user.email
        }

        users.append(user_data)
        save_data(USERS_FILE, users)

        print(f"User created successfully: {user}")

    elif args.command == "list-users":

        if not users:
            print("No users found.")

        else:
            print("Users:")

            for user in users:
                print(
                    f"Name: {user['name']} | "
                    f"Email: {user['email']}"
                )

    elif args.command == "add-project":

        user = next(
            (
                user for user in users
                if user["name"] == args.user
            ),
            None
        )

        if user is None:
            print(f"User '{args.user}' not found.")

        else:
            project = Project(
                args.title,
                args.description,
                args.due_date
            )

            project_data = {
                "user_email": user["email"],
                "title": project.title,
                "description": project.description,
                "due_date": project.due_date
            }

            projects.append(project_data)

            save_data(PROJECTS_FILE, projects)

            print(f"Project created successfully: {project}")

    elif args.command == "list-projects":

        if not projects:
            print("No projects found.")

        else:
            print("Projects:")

            for project in projects:
                print(
                    f"Title: {project['title']} | "
                    f"Description: {project['description']} | "
                    f"Due Date: {project['due_date']} | "
                    f"Owner: {project['user_email']}"
                )

    elif args.command == "add-task":

        project = next(
            (
                project for project in projects
                if project["title"] == args.project
            ),
            None
        )

        if project is None:
            print(f"Project '{args.project}' not found.")

        else:
            task = Task(
                args.title,
                assigned_to=args.assigned_to
            )

            task_data = {
                "project_title": project["title"],
                "title": task.title,
                "status": task.status,
                "assigned_to": task.assigned_to
            }

            tasks.append(task_data)

            save_data(TASKS_FILE, tasks)

            print(f"Task created successfully: {task}")

    elif args.command == "list-tasks":

        if not tasks:
            console.print("[yellow]No tasks found.[/yellow]")

        else:
            table = Table(title="Project Management Tasks")

            table.add_column("Project", style="cyan")
            table.add_column("Task Title", style="green")
            table.add_column("Status", style="yellow")
            table.add_column("Assigned To", style="magenta")

            for task in tasks:
                table.add_row(
                    task["project_title"],
                    task["title"],
                    task["status"],
                    task["assigned_to"]
                )

            console.print(table)

    elif args.command == "complete-task":

        task = next(
            (
                task for task in tasks
                if task["project_title"] == args.project
                and task["title"] == args.title
            ),
            None
        )

        if task is None:
            print("Task not found.")

        else:
            task["status"] = "Completed"

            save_data(TASKS_FILE, tasks)

            print(
                f"Task '{task['title']}' marked as completed."
            )

    else:
        parser.print_help()


if __name__ == "__main__":
    main()