"""Student Record and Academic Management System - Version 3."""
from student_manager import (
    add_student, search_student, update_student, delete_student,
    calculate_average, calculate_grade, generate_report,
    list_students, save_data, load_data
)

DATA_FILE = "data/students.json"


def read_int(prompt):
    while True:
        try:
            return int(input(prompt))
        except ValueError:
            print("Invalid input. Please enter a whole number.")


def read_marks():
    marks = []
    for subject_no in range(1, 4):
        while True:
            try:
                mark = float(input(f"Enter marks for subject {subject_no} (0-100): "))
                if 0 <= mark <= 100:
                    marks.append(mark)
                    break
                print("Marks must be between 0 and 100.")
            except ValueError:
                print("Please enter a valid number.")
    return marks


def menu():
    students = load_data(DATA_FILE)
    while True:
        print("\n========== STUDENT RECORD MANAGEMENT SYSTEM ==========")
        print("1. Add student")
        print("2. Search student")
        print("3. Update student")
        print("4. Delete student")
        print("5. Display all students")
        print("6. Generate student report")
        print("7. Save records")
        print("8. Exit")
        choice = input("Enter your choice (1-8): ").strip()

        try:
            if choice == "1":
                roll = input("Enter roll number: ").strip()
                name = input("Enter student name: ").strip()
                if not roll or not name:
                    raise ValueError("Roll number and name cannot be empty.")
                attendance = float(input("Enter attendance percentage (0-100): "))
                if not 0 <= attendance <= 100:
                    raise ValueError("Attendance must be between 0 and 100.")
                marks = read_marks()
                add_student(students, {
                    "roll_no": roll, "name": name,
                    "attendance": attendance, "marks": marks
                })
                save_data(students, DATA_FILE)
                print("Student added and saved successfully.")

            elif choice == "2":
                roll = input("Enter roll number to search: ").strip()
                student = search_student(students, roll)
                if student:
                    print(generate_report(student))
                else:
                    print("Student record not found.")

            elif choice == "3":
                roll = input("Enter roll number to update: ").strip()
                student = search_student(students, roll)
                if not student:
                    print("Student record not found.")
                    continue
                new_name = input(f"New name [{student['name']}]: ").strip()
                if new_name:
                    student["name"] = new_name
                update_att = input("Update attendance? (y/n): ").strip().lower()
                if update_att == "y":
                    attendance = float(input("Enter new attendance (0-100): "))
                    if not 0 <= attendance <= 100:
                        raise ValueError("Attendance must be between 0 and 100.")
                    student["attendance"] = attendance
                update_marks_choice = input("Update marks? (y/n): ").strip().lower()
                if update_marks_choice == "y":
                    student["marks"] = read_marks()
                save_data(students, DATA_FILE)
                print("Student updated successfully.")

            elif choice == "4":
                roll = input("Enter roll number to delete: ").strip()
                if delete_student(students, roll):
                    save_data(students, DATA_FILE)
                    print("Student deleted successfully.")
                else:
                    print("Student record not found.")

            elif choice == "5":
                list_students(students)

            elif choice == "6":
                roll = input("Enter roll number for report: ").strip()
                student = search_student(students, roll)
                if student:
                    report = generate_report(student)
                    print(report)
                    os.makedirs("reports", exist_ok=True)
                    with open(f"reports/report_{roll}.txt", "w", encoding="utf-8") as file:
                        file.write(report)
                    print("Report saved in reports folder.")
                else:
                    print("Student record not found.")

            elif choice == "7":
                save_data(students, DATA_FILE)
                print("All records saved.")

            elif choice == "8":
                save_data(students, DATA_FILE)
                print("Records saved. Thank you!")
                break
            else:
                print("Invalid menu choice. Select a number from 1 to 8.")

        except (ValueError, OSError) as error:
            print(f"Error: {error}")
        except Exception as error:
            print(f"Unexpected error: {error}")


if __name__ == "__main__":
    import os
    menu()
