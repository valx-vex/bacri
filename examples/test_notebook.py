import notebook


def texts(path):
    return [note["text"] for note in notebook.notes(path)]


def test_an_empty_notebook(tmp_path):
    assert notebook.notes(tmp_path / "notes.json") == []


def test_a_note_is_kept(tmp_path):
    path = tmp_path / "notes.json"
    assert notebook.add(path, "buy cedar") == 1
    assert texts(path) == ["buy cedar"]


def test_notes_come_oldest_first(tmp_path):
    path = tmp_path / "notes.json"
    notebook.add(path, "one")
    notebook.add(path, "two")
    assert texts(path) == ["one", "two"]


def test_a_note_can_be_removed(tmp_path):
    path = tmp_path / "notes.json"
    first = notebook.add(path, "one")
    notebook.add(path, "two")
    notebook.remove(path, first)
    assert texts(path) == ["two"]
