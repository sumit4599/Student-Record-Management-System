# Exception Handling Report

| Possible problem | Handling approach |
|---|---|
| Non-numeric marks | `ValueError` handling and re-entry |
| Marks outside 0–100 | Range validation |
| Attendance outside 0–100 | Range validation |
| Duplicate roll number | Explicit duplicate check |
| Missing student | Search returns `None`; user sees message |
| Missing JSON file | `FileNotFoundError`; load empty list |
| Invalid JSON content | `JSONDecodeError` converted to clear `ValueError` |
| Invalid menu option | Menu validation message |
| File write/read failure | `OSError` handling |

The menu loop continues after handled input and file errors so the user can correct the input or select another operation.
