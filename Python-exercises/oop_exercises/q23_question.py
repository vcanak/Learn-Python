"""
QUESTION 23: The School Attendance Register

At a language school, coordinator Derya receives weekly attendance data as CSV
files. She does not want to calculate everything by hand anymore. She wants a
small OOP system that can read the CSV file, turn each row into an object, and
then export a clean attendance report.

This exercise should combine file operations with OOP. The important idea is
that a CSV file stores raw text data, but classes can organize that data into
meaningful objects with behavior.

Here is what Derya needs:

- A Student class with:
    - student_id
    - name
    - attended_lessons
    - total_lessons
- The Student class should have:
    - attendance_rate() -> returns the attendance percentage
    - status() -> returns:
        - "Regular" if attendance is 75 or higher
        - "At Risk" if attendance is below 75
    - __str__ -> readable summary of the student
- If total_lessons is 0, attendance_rate() should return 0.0 instead of
  crashing with division by zero.

- An AttendanceRegister class with:
    - course_name
    - students
- students should store Student objects.
- The AttendanceRegister class should have:
    - add_student(student)
    - load_from_csv(file_path)
        - reads a CSV file using csv.DictReader
        - expected columns:
            student_id,name,attended_lessons,total_lessons
        - creates Student objects from each row
    - save_report(file_path)
        - writes a new CSV file using csv.DictWriter
        - output columns should be:
            student_id,name,attendance_rate,status
    - at_risk_students() -> returns students below 75 attendance
    - summary() -> returns a multi-line string showing:
        - course name
        - total number of students
        - average attendance
        - number of at-risk students
    - __len__ so len(register) works
    - __iter__ so:
        for student in register:
            ...

- Write a function build_attendance_report(register, input_file, output_file)
  that:
    - loads student data from input_file
    - saves the clean report to output_file
    - returns a readable multi-line summary string

Create the class, the register class, and the helper function.

Use a CSV file like this for testing:
    student_id,name,attended_lessons,total_lessons
    S-101,Ayse Kaya,18,20
    S-102,Can Demir,12,20
    S-103,Zeynep Arslan,20,20
    S-104,Mert Yildiz,7,10

Test with:
    register = AttendanceRegister("Spoken English")
    print(build_attendance_report(
        register,
        "q23_sample_attendance.csv",
        "q23_attendance_report.csv"
    ))

    print(f"Total students: {len(register)}")

    for student in register:
        print(student)

    print("At-risk students:")
    for student in register.at_risk_students():
        print(student.name)

OOP Concepts: composition, instance methods, __iter__, __len__, csv.DictReader, csv.DictWriter
"""
