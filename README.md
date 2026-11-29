# Student Record and Academic Management System – Version 3

A menu-driven Python application for managing student details, marks, attendance and report cards. Student records are stored permanently in a JSON file.

## Features
- Add, search, update and delete student records
- Validate marks and attendance
- Calculate average, highest mark, lowest mark and grade
- Generate and save report cards
- Save and load records using JSON
- Handle invalid input and file errors

## Requirements
- Python 3.8 or later
- No third-party Python packages required

## How to run
1. Download or clone this repository.
2. Open the project folder in VS Code.
3. Open the terminal in the project root.
4. Run:

```bash
python src/main.py
```

## Run automated tests

```bash
python -m unittest discover -s tests -v
```

## Project structure

```text
Student_Record_Management_System_V3/
├── src/
│   ├── main.py
│   └── student_manager.py
├── data/
│   └── students.json
├── reports/
├── documentation/
│   ├── 01_Functional_Design_Document.md
│   ├── 02_Algorithm_Collection.md
│   ├── 03_Flowcharts.md
│   ├── 04_Pseudocode.md
│   ├── 05_Function_Documentation.md
│   ├── 06_Exception_Handling_Report.md
│   └── 07_Testing_Report.md
├── screenshots/
├── tests/
│   └── test_student_manager.py
└── README.md
```

## Grade rules used
| Average | Grade |
|---:|---|
| 90–100 | A+ |
| 80–89.99 | A |
| 70–79.99 | B |
| 60–69.99 | C |
| 50–59.99 | D |
| 40–49.99 | E |
| Below 40 | F |

Confirm the grade boundaries with your instructor if a different grading scheme is prescribed.

## Data and privacy
The application writes student information to `data/students.json`. Use sample or authorized academic data only. Do not upload real personal student data to a public GitHub repository.

## Author
Student: ____________________
PRN: ____________________
Class / Division: ____________________
Subject: ____________________
