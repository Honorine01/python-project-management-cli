from main import load_data, save_data


def test_save_and_load_data(tmp_path):
    file_path = tmp_path / "test_data.json"

    sample_data = [
        {
            "name": "Honorine",
            "email": "honorine@gmail.com"
        }
    ]

    save_data(file_path, sample_data)

    loaded_data = load_data(file_path)

    assert loaded_data == sample_data


def test_load_data_from_missing_file(tmp_path):
    file_path = tmp_path / "missing.json"

    loaded_data = load_data(file_path)

    assert loaded_data == []

def test_load_data_from_invalid_json(tmp_path):
    file_path = tmp_path / "invalid.json"

    file_path.write_text("This is not valid JSON")

    loaded_data = load_data(file_path)

    assert loaded_data == []    

def test_save_data_updates_existing_file(tmp_path):
    file_path = tmp_path / "tasks.json"

    original_data = [
        {
            "title": "Design homepage",
            "status": "Pending"
        }
    ]

    updated_data = [
        {
            "title": "Design homepage",
            "status": "Completed"
        }
    ]

    save_data(file_path, original_data)
    save_data(file_path, updated_data)

    loaded_data = load_data(file_path)

    assert loaded_data == updated_data    

def test_load_data_from_empty_file(tmp_path):
    file_path = tmp_path / "empty.json"

    file_path.write_text("")

    loaded_data = load_data(file_path)

    assert loaded_data == []    