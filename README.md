# Python Project Management CLI Tool

## 1. Project Overview

The Python Project Management CLI Tool is a command-line application developed using Python. It allows users to manage users, projects, and tasks through terminal commands.

The application uses Object-Oriented Programming (OOP) principles and JSON files to store information persistently.

## 2. Features

The application provides the following features:

- Add and view users.
- Create and view projects.
- Add tasks to projects.
- Assign tasks to users.
- View all tasks.
- Mark tasks as completed.
- Store and retrieve information using JSON files.
- Display task information in formatted tables using Rich.
- Validate user input using Python properties and setters.

## 3. Technologies Used

- Python 3
- JSON
- Argparse
- Rich
- Pytest
- Git and GitHub

## 4. Project Structure

```text
python-project-management-cli/
│
├── main.py
├── requirements.txt
│
├── models/
│   ├── __init__.py
│   ├── user.py
│   ├── project.py
│   └── task.py
│
├── data/
│   ├── users.json
│   ├── projects.json
│   └── tasks.json
│
├── utils/
│   └── __init__.py
│
└── tests/
    ├── test_data.py
    ├── test_project.py
    ├── test_task.py
    └── test_user.py
```

## 5. Setup Instructions

### Prerequisites

Make sure you have Python 3 and pip installed.

### Step 1: Clone the repository

```bash
git clone git@github.com:Honorine01/python-project-management-cli.git
```

### Step 2: Navigate into the project directory

```bash
cd python-project-management-cli
```

### Step 3: Install the dependencies

```bash
python -m pip install -r requirements.txt
```

## 6. How to Run the CLI Commands

The application is operated through the terminal.

### Display available commands

```bash
python main.py --help
```

### Add a user

```bash
python main.py add-user --name "Honorine" --email "honorine@gmail.com"
```

### List users

```bash
python main.py list-users
```

### Add a project

```bash
python main.py add-project --user "Honorine" --title "Website Development" --description "Building a company website" --due-date "2027-01-30"
```

### List projects

```bash
python main.py list-projects
```

### Add a task

```bash
python main.py add-task --project "Website Development" --title "Design homepage" --assigned-to "Honorine"
```

### List tasks

```bash
python main.py list-tasks
```

### Mark a task as completed

```bash
python main.py complete-task --project "Website Development" --title "Design homepage"
```

## 7. Data Storage

The application uses JSON files to store information:

- `users.json` stores user details.
- `projects.json` stores project information.
- `tasks.json` stores task details and their statuses.

This allows information to remain available after the application is closed.

## 8. Running Tests

The project uses Pytest for automated testing.

To run all tests, execute:

```bash
python -m pytest -v
```

The tests cover:

- User creation and validation.
- Project creation and task relationships.
- Task creation, assignment, and status updates.
- JSON data saving and loading.

## 9. Author

Developed as a Python Project Management CLI Tool project using Python and Object-Oriented Programming principles.