import pytest

from models.task import Task


def test_task_starts_as_pending():
    task = Task("Design homepage")

    assert task.status == "Pending"


def test_mark_task_as_completed():
    task = Task("Design homepage")

    task.mark_complete()

    assert task.status == "Completed"


def test_invalid_task_status():
    with pytest.raises(ValueError):
        Task("Design homepage", status="Started")


def test_task_rejects_empty_title():
    with pytest.raises(ValueError):
        Task("")

def test_task_can_be_in_progress():
    task = Task("Build login page", status="In Progress")

    assert task.status == "In Progress" 

def test_task_can_be_assigned_to_a_user():
    task = Task(
        "Design homepage",
        assigned_to="Honorine"
    )

    assert task.assigned_to == "Honorine"    

def test_task_status_can_be_updated():
    task = Task("Build login page")

    task.status = "In Progress"

    assert task.status == "In Progress"     

def test_task_rejects_invalid_status_update():
    task = Task("Build login page")

    with pytest.raises(ValueError):
        task.status = "Started"     

def test_mark_in_progress_task_as_completed():
    task = Task("Build login page", status="In Progress")

    task.mark_complete()

    assert task.status == "Completed"             