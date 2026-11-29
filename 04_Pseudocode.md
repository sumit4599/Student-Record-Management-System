# Pseudocode Development

## ADD_STUDENT
```
BEGIN
  INPUT roll_number, name, attendance, marks
  IF roll_number or name is empty THEN
      DISPLAY "Invalid details"
  ELSE IF roll_number already exists THEN
      DISPLAY "Duplicate roll number"
  ELSE
      VALIDATE marks and attendance
      APPEND student record
      SAVE records
      DISPLAY "Student added"
  END IF
END
```

## SEARCH_STUDENT
```
BEGIN
  INPUT roll_number
  FOR each student in students
      IF student.roll_number = roll_number THEN
          DISPLAY student
          RETURN student
      END IF
  END FOR
  DISPLAY "Not found"
  RETURN NULL
END
```

## UPDATE_STUDENT
```
BEGIN
  INPUT roll_number
  student = SEARCH_STUDENT(roll_number)
  IF student is NULL THEN
      DISPLAY "Not found"
  ELSE
      INPUT new details
      VALIDATE new details
      UPDATE student
      SAVE records
  END IF
END
```

## DELETE_STUDENT
```
BEGIN
  INPUT roll_number
  student = SEARCH_STUDENT(roll_number)
  IF student exists THEN
      REMOVE student
      SAVE records
      DISPLAY "Deleted"
  ELSE
      DISPLAY "Not found"
  END IF
END
```

## CALCULATE_AVERAGE
```
BEGIN
  INPUT marks
  IF length(marks) = 0 THEN
      RETURN 0
  END IF
  average = SUM(marks) / LENGTH(marks)
  RETURN average
END
```

## CALCULATE_GRADE
```
BEGIN
  INPUT average
  IF average >= 90 THEN grade = "A+"
  ELSE IF average >= 80 THEN grade = "A"
  ELSE IF average >= 70 THEN grade = "B"
  ELSE IF average >= 60 THEN grade = "C"
  ELSE IF average >= 50 THEN grade = "D"
  ELSE IF average >= 40 THEN grade = "E"
  ELSE grade = "F"
  RETURN grade
END
```

## GENERATE_REPORT
```
BEGIN
  INPUT roll_number
  student = SEARCH_STUDENT(roll_number)
  IF student exists THEN
      average = CALCULATE_AVERAGE(student.marks)
      highest = MAX(student.marks)
      lowest = MIN(student.marks)
      grade = CALCULATE_GRADE(average)
      DISPLAY student details, average, highest, lowest, grade
      SAVE report file
  ELSE
      DISPLAY "Not found"
  END IF
END
```

## SAVE_DATA
```
BEGIN
  OPEN data file in write mode
  WRITE student list in JSON format
  CLOSE file
END
```

## LOAD_DATA
```
BEGIN
  TRY
      OPEN data file in read mode
      READ JSON records
      RETURN records
  IF file missing
      RETURN empty list
  IF JSON invalid
      DISPLAY data error
END
```
