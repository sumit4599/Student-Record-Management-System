# Testing Report

Run automated tests from the project root:

```bash
python -m unittest discover -s tests -v
```

## Test cases

| ID | Test | Input / condition | Expected result |
|---|---|---|---|
| TC01 | Add student | New roll number | Record added |
| TC02 | Duplicate roll | Existing roll number | Duplicate error |
| TC03 | Search existing | Existing roll | Student returned |
| TC04 | Search missing | Unknown roll | `None` / not found |
| TC05 | Update student | Existing roll and new name | Name updated |
| TC06 | Delete student | Existing roll | Record removed |
| TC07 | Average | 80, 90, 100 | 90 |
| TC08 | Grade | Average 90 | A+ |
| TC09 | Save/load | Valid list and JSON path | Same data loaded |
| TC10 | Missing file | Non-existing path | Empty list |
| TC11 | Invalid marks | Marks below 0 or above 100 | Validation error |
| TC12 | Invalid menu | Choice outside 1–8 | Error message; menu continues |

## Testing types performed
- Unit testing: individual functions tested in `tests/test_student_manager.py`.
- Module testing: student-management functions tested together.
- File testing: JSON save/load tested using a temporary file.
- Exception testing: duplicate roll number tested; interactive input validation included.
- Boundary testing: grade boundaries and marks range should be checked manually at 0, 40, 50, 60, 70, 80, 90 and 100.
- Integration testing: run `python src/main.py` and test the menu from registration through report generation and exit.

## Actual results
Fill this section after running the program and tests on your computer. Add screenshots of successful test output in the `screenshots` folder.
