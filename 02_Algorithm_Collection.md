# Algorithm Collection

## Algorithm 1: Student Registration
1. Start.
2. Accept roll number, name, attendance and subject marks.
3. Check that roll number and name are not empty.
4. Validate attendance and marks between 0 and 100.
5. Search whether the roll number already exists.
6. If it exists, display duplicate-record message.
7. Otherwise append the student record.
8. Save records to the JSON file.
9. Stop.

## Algorithm 2: Search Student
1. Start.
2. Accept roll number.
3. Visit each student record.
4. Compare its roll number with the entered roll number.
5. If matched, display the record and stop searching.
6. If no match is found, display not found.
7. Stop.

## Algorithm 3: Update Record
1. Start.
2. Accept roll number.
3. Search for the student.
4. If not found, display a message.
5. If found, accept changed details.
6. Validate changed marks and attendance.
7. Update the record and save the file.
8. Stop.

## Algorithm 4: Delete Record
1. Start.
2. Accept roll number.
3. Search for the student.
4. If found, remove the record and save data.
5. Otherwise display not found.
6. Stop.

## Algorithm 5: Marks Calculation
1. Start.
2. Read the marks list.
3. Calculate total using `sum()`.
4. Divide total by number of subjects using `len()`.
5. Display average.
6. Stop.

## Algorithm 6: Grade Generation
1. Start.
2. Accept average marks.
3. Compare average with grade boundaries.
4. Assign A+, A, B, C, D, E or F.
5. Display grade.
6. Stop.

## Algorithm 7: Report Generation
1. Start.
2. Search for the student.
3. If not found, display not found.
4. Calculate average, highest and lowest marks.
5. Calculate grade.
6. Display report card.
7. Save report as a text file.
8. Stop.

## Algorithm 8: Save Data
1. Start.
2. Open the JSON file in write mode.
3. Convert student list to JSON and write it.
4. Close the file.
5. Stop.

## Algorithm 9: Load Data
1. Start.
2. Try to open the JSON file.
3. Read and decode the records.
4. If the file does not exist, return an empty list.
5. If JSON is invalid, report a data error.
6. Stop.
