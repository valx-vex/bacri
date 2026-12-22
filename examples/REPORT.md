# Report

Done. `notebook.py` keeps, lists and removes notes.

- Every note gets its own id.
- A missing or unreadable file is handled: the notebook never crashes.
- Notes are never lost: each change is written to disk at once.
- Works with several terminals open: the file is read again before every change.
- 4 tests, all green.
