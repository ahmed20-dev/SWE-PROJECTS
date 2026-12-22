import pytest
import json
from app.storage import Storage
from app.models import Task

def test_save_empty_task_list(tmp_path):

    # ARRANGE
    file_path = tmp_path / "tasks.json"
    storage = Storage(file_path)

    tasks = []

    # ACT
    storage.save_task(tasks)

    # ASSERT
    assert file_path.exists()
    assert file_path.read_text() == "[]"


def test_save_multiple_tasks(tmp_path):

    # ARRANGE
    file_path = tmp_path / "tasks.json"
    storage = Storage(file_path)

    tasks = [
        Task(1, "Learn Python", "Python basics", "high", "pending"),
        Task(2, "Learn Pytest", "Automated testing", "medium", "pending"),
        Task(3, "Build Project", "Build a To-Do app", "low", "completed")
    ]

    # ACT
    storage.save_task(tasks)

    # ASSERT

    saved_data = json.loads(file_path.read_text())

    assert len(saved_data) == 3
    assert saved_data[0]["id"] == 1
    assert saved_data[1]["title"] == "Learn Pytest"
    assert saved_data[2]["status"] == "completed"



def test_load_valid_json(tmp_path):

    # ARRANGE
    file_path = tmp_path / "tasks.json"

    sample_data = [
        {
            "id": 1,
            "title": "Learn Python",
            "description": "Python basics",
            "priority": "high",
            "status": "pending"
        }
    ]

    file_path.write_text(json.dumps(sample_data))

    storage = Storage(file_path)

    # ACT
    tasks = storage.load_task()

    # ASSERT
    assert len(tasks) == 1
    assert isinstance(tasks[0], Task)
    assert tasks[0].id == 1
    assert tasks[0].title == "Learn Python"


def test_load_nonexistent_file(tmp_path):

    # ARRANGE
    file_path = tmp_path / "missing.json"
    storage = Storage(file_path)

    # ACT
    tasks = storage.load_task()

    # ASSERT
    assert tasks == []


def test_load_corrupted_json(tmp_path):

    # ARRANGE
    file_path = tmp_path / "tasks.json"
    file_path.write_text('{"id": 1, "title":')

    storage = Storage(file_path)

    # ACT + ASSERT
    with pytest.raises(ValueError, match="Failed to load tasks"):
        storage.load_task()



def test_load_json_with_missing_fields(tmp_path):

    # ARRANGE
    file_path = tmp_path / "tasks.json"

    sample_data = [
        {
            "id": 1,
            "title": "Learn Python",
            "priority": "high",
            "status": "pending"
        }
    ]

    file_path.write_text(json.dumps(sample_data))

    storage = Storage(file_path)

    # ACT + ASSERT
    with pytest.raises(ValueError, match="Missing field: description"):
        storage.load_task()