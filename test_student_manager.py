import os
import sys
import tempfile
import unittest

sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "src")))
from student_manager import (
    add_student, search_student, update_student, delete_student,
    calculate_average, calculate_grade, save_data, load_data
)


class StudentManagerTests(unittest.TestCase):
    def setUp(self):
        self.students = [{
            "roll_no": "101", "name": "Asha",
            "attendance": 90, "marks": [80, 85, 90]
        }]

    def test_add_student(self):
        add_student(self.students, {
            "roll_no": "102", "name": "Ravi",
            "attendance": 80, "marks": [70, 75, 80]
        })
        self.assertEqual(len(self.students), 2)

    def test_duplicate_roll_number(self):
        with self.assertRaises(ValueError):
            add_student(self.students, {
                "roll_no": "101", "name": "Duplicate",
                "attendance": 80, "marks": [70, 75, 80]
            })

    def test_search_student(self):
        self.assertEqual(search_student(self.students, "101")["name"], "Asha")

    def test_update_student(self):
        self.assertTrue(update_student(self.students, "101", name="Asha Patil"))
        self.assertEqual(self.students[0]["name"], "Asha Patil")

    def test_delete_student(self):
        self.assertTrue(delete_student(self.students, "101"))
        self.assertEqual(len(self.students), 0)

    def test_average_and_grade(self):
        self.assertAlmostEqual(calculate_average([80, 90, 100]), 90)
        self.assertEqual(calculate_grade(90), "A+")

    def test_file_save_load(self):
        with tempfile.TemporaryDirectory() as folder:
            path = os.path.join(folder, "students.json")
            save_data(self.students, path)
            self.assertEqual(load_data(path), self.students)


if __name__ == "__main__":
    unittest.main()
