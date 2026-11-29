# Functional Design Document

## Project title
Student Record and Academic Management System – Version 3

## 1. Problem statement
Maintaining student details, marks and attendance manually can cause errors and make searching or updating records difficult. This application provides a menu-driven system to manage student information and store it permanently in a JSON file.

## 2. Objectives
- Register student details.
- Search, update and delete student records.
- Calculate average marks and grades.
- Generate student report cards.
- Store and retrieve records using file handling.
- Handle invalid inputs and runtime errors.

## 3. Users
The intended user is a teacher, administrator or student working with a local student-record dataset.

## 4. Input
- Roll number
- Student name
- Three subject marks (0–100)
- Attendance percentage (0–100)
- Menu choice

## 5. Processing
The program validates input, performs the selected operation, calculates average/grade when required, and reads/writes the records in JSON format.

## 6. Output
- Confirmation or error messages
- Student details
- Average, highest and lowest marks
- Grade
- Saved text report card

## 7. Modules
| Module | Responsibility |
|---|---|
| Add student | Register a unique roll number |
| Search student | Find a record by roll number |
| Update student | Modify name, marks or attendance |
| Delete student | Remove a record |
| Calculate average | Find mean of marks |
| Calculate grade | Assign grade from average |
| Generate report | Prepare report card |
| Save data | Write JSON records |
| Load data | Read saved JSON records |

## 8. Assumptions
- Each roll number is unique.
- The application stores three subject marks per student.
- Marks and attendance are percentages from 0 to 100.
- Data is stored locally in `data/students.json`.
- Grade boundaries are the rules implemented in `src/student_manager.py`.
