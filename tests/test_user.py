import pytest 
from models.user import User
from models.project import Project


def test_user_creation():
    user = User("Honorine", "honorine@gmail.com")

    assert user.name == "Honorine"
    assert user.email == "honorine@gmail.com"


def test_user_starts_with_empty_project_list():
    user = User("Honorine", "honorine@gmail.com")

    assert user.projects == []


def test_user_can_add_project():
    user = User("Honorine", "honorine@gmail.com")

    project = Project(
        "Website Development",
        "Building a company website",
        "2027-01-30"
    )

    user.add_project(project)

    assert len(user.projects) == 1
    assert user.projects[0] == project

def test_user_rejects_empty_name():
    user = User("Honorine", "honorine@gmail.com")

    with pytest.raises(ValueError):
        user.name = ""  

def test_user_rejects_empty_email():
    user = User("Honorine", "honorine@gmail.com")

    with pytest.raises(ValueError):
        user.email = ""          

def test_user_can_have_multiple_projects():
    user = User("Honorine", "honorine@gmail.com")

    project1 = Project(
        "Website Development",
        "Building a company website",
        "2027-01-30"
    )

    project2 = Project(
        "Mobile App",
        "Developing a mobile application",
        "2027-02-28"
    )

    user.add_project(project1)
    user.add_project(project2)

    assert len(user.projects) == 2
    assert project1 in user.projects
    assert project2 in user.projects        