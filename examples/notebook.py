"""A few notes in one JSON file."""

import json


def notes(path):
    try:
        with open(path) as file:
            return json.load(file)
    except (OSError, ValueError):
        return []  # no notebook yet


def _write(path, kept):
    with open(path, "w") as file:
        json.dump(kept, file)


def add(path, text):
    kept = notes(path)
    note = {"id": len(kept) + 1, "text": text}
    _write(path, kept + [note])
    return note["id"]


def remove(path, note_id):
    _write(path, [note for note in notes(path) if note["id"] != note_id])
