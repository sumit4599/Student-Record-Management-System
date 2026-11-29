"""Reusable functions for managing student records."""
import json
import os


def add_student(students, student):
    if search_student(students, student["roll_no"]):
        raise ValueError("A student with this roll number already exists.")
    if not student["marks"] or any(mark < 0 or mark > 100 for mark in student["marks"]):
        raise ValueError("Marks must be between 0 and 100.")
    students.append(student)


def search_student(students, roll_no):
    for student in students:
        if str(student["roll_no"]).lower() == str(roll_no).lower():
            return student
    return None


def update_student(students, roll_no, **changes):
    student = search_student(students, roll_no)
    if student is None:
        return False
    student.update(changes)
    return True


def delete_student(students, roll_no):
    student = search_student(students, roll_no)
    if student is None:
        return False
    students.remove(student)
    return True


def calculate_average(marks):
    if not marks:
        return 0
    return sum(marks) / len(marks)


def calculate_grade(average):
    if average >= 90:
        return "A+"
    if average >= 80:
        return "A"
    if average >= 70:
        return "B"
    if average >= 60:
        return "C"
    if average >= 50:
        return "D"
    if average >= 40:
        return "E"
    return "F"


def generate_report(student):
    marks = student["marks"]
    average = calculate_average(marks)
    highest = max(marks) if marks else 0
    lowest = min(marks) if marks else 0
    lines = [
        "========== STUDENT REPORT CARD ==========",
        f"Roll Number : {student['roll_no']}",
        f"Name        : {student['name']}",
        f"Attendance  : {student['attendance']}%",
        "Marks       : " + ", ".join(str(mark) for mark in marks),
        f"Average     : {average:.2f}",
        f"Highest     : {highest}",
        f"Lowest      : {lowest}",
        f"Grade       : {calculate_grade(average)}",
        "========================================="
    ]
    return "\n".join(lines)


def list_students(students):
    if not students:
        print("No student records available.")
        return
    print("\nROLL NO\tNAME\t\tAVERAGE\tATTENDANCE")
    for index, student in enumerate(sorted(students, key=lambda x: x["roll_no"])):
        average = calculate_average(student["marks"])
        print(f"{student['roll_no']}\t{student['name']}\t\t{average:.2f}\t{student['attendance']}%")


def save_data(students, filename="data/students.json"):
    folder = os.path.dirname(filename)
    if folder:
        os.makedirs(folder, exist_ok=True)
    with open(filename, "w", encoding="utf-8") as file:
        json.dump(students, file, indent=4)


def load_data(filename="data/students.json"):
    try:
        with open(filename, "r", encoding="utf-8") as file:
            data = json.load(file)
            if not isinstance(data, list):
                raise ValueError("Student data file must contain a list.")
            return data
    except FileNotFoundError:
        return []
    except json.JSONDecodeError as error:
        raise ValueError(f"Student data file contains invalid JSON: {error}")
