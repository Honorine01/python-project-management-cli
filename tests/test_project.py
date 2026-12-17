import pytest

from models.project import Project
from models.task import Task


def test_project_starts_with_empty_task_list():
    project = Project(
        "Website Development",
        "Building a company website",
        "2027-01-30"
    )

    assert project.tasks == []


def test_project_can_add_task():
    project = Project(
        "Website Development",
        "Building a company website",
        "2027-01-30"
    )

    task = Task("Design homepage")

    project.add_task(task)

    assert len(project.tasks) == 1
    assert project.tasks[0] == task


def test_project_rejects_empty_title():
    project = Project(
        "Website Development",
        "Building a company website",
        "2027-01-30"
    )

    with pytest.raises(ValueError):
        project.title = ""

def test_project_rejects_empty_description():
    project = Project(
        "Website Development",
        "Building a company website",
        "2027-01-30"
    )

    with pytest.raises(ValueError):
        project.description = ""        

def test_project_rejects_empty_due_date():
    project = Project(
        "Website Development",
        "Building a company website",
        "2027-01-30"
    )

    with pytest.raises(ValueError):
        project.due_date = ""        

def test_project_can_have_multiple_tasks():
    project = Project(
        "Website Development",
        "Building a company website",
        "2027-01-30"
    )

    task1 = Task("Design homepage")
    task2 = Task("Build login page")

    project.add_task(task1)
    project.add_task(task2)

    assert len(project.tasks) == 2
    assert task1 in project.tasks
    assert task2 in project.tasks        