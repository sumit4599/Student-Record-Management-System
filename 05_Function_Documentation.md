# Function Documentation

| Function | Purpose | Input | Output |
|---|---|---|---|
| `add_student()` | Adds a unique student | list, student dictionary | Updates list |
| `search_student()` | Finds by roll number | list, roll number | Student or `None` |
| `update_student()` | Updates fields | list, roll, keyword changes | True/False |
| `delete_student()` | Removes student | list, roll number | True/False |
| `calculate_average()` | Calculates mean | marks list | Numeric average |
| `calculate_grade()` | Assigns grade | average | Grade string |
| `generate_report()` | Builds report card | student dictionary | Report text |
| `list_students()` | Displays all records | student list | Printed table |
| `save_data()` | Stores records in JSON | list, file path | Writes file |
| `load_data()` | Reads JSON records | file path | Student list |

## Built-in functions used
- `sum()` – adds all subject marks.
- `max()` – finds the highest mark.
- `min()` – finds the lowest mark.
- `len()` – counts marks.
- `sorted()` – sorts students by roll number.
- `enumerate()` – provides an index while iterating.
