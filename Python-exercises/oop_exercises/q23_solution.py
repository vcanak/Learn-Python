"""
SOLUTION 23: The School Attendance Register

Why CSV file handling matters here:
- CSV is one of the most common file formats for simple business and school
  records.
- A CSV file stores raw text, but an OOP design can convert each row into a
  proper object with useful behavior.
- This makes the code easier to read because the file logic and the attendance
  logic each have a clear place.

Purpose of this exercise:
- Show how csv.DictReader can turn file rows into dictionaries.
- Show how a manager class can own many smaller objects.
- Show how csv.DictWriter can export a cleaner summary file.

Simple analogy:
- Think of a school office receiving paper attendance forms. The CSV file is
  the stack of forms, the Student objects are the cleaned student cards, and
  the AttendanceRegister is the office cabinet that organizes everything.

One clear approach is demonstrated below.
"""

import csv
import os


class Student:
    """
    Store attendance information for one student.

    This class is intentionally small. It represents one row from the input
    CSV file and adds behavior such as attendance calculations.
    """

    def __init__(self, student_id, name, attended_lessons, total_lessons):
        # Save the raw values directly on the object so the rest of the
        # program can work with a clear, object-based representation.
        self.student_id = student_id
        self.name = name
        self.attended_lessons = attended_lessons
        self.total_lessons = total_lessons

    def attendance_rate(self):
        """
        Return attendance as a percentage.

        We guard against division by zero because a file could contain a
        student whose total lesson count is 0.
        """
        if self.total_lessons == 0:
            return 0.0
        return (self.attended_lessons / self.total_lessons) * 100

    def status(self):
        """
        Convert the numeric attendance rate into a readable label.
        """
        if self.attendance_rate() >= 75:
            return "Regular"
        return "At Risk"

    def to_report_row(self):
        """
        Convert the object back into a dictionary.

        DictWriter expects dictionaries whose keys match the CSV header names,
        so this helper prepares exactly that structure.
        """
        return {
            "student_id": self.student_id,
            "name": self.name,
            "attendance_rate": f"{self.attendance_rate():.2f}",
            "status": self.status(),
        }

    def __str__(self):
        """
        Return a readable description for printing.
        """
        return (
            f"{self.student_id} - {self.name} | "
            f"Attendance: {self.attendance_rate():.2f}% | "
            f"Status: {self.status()}"
        )


class AttendanceRegister:
    """
    Manage many Student objects for one course.

    This class is the main OOP "owner" in the exercise. It keeps the
    collection of students and handles the file operations.
    """

    def __init__(self, course_name):
        # The course name identifies which class this register belongs to.
        self.course_name = course_name

        # We store Student objects in a normal list so the register can be
        # iterated, counted, filtered, and exported easily.
        self.students = []

    def add_student(self, student):
        """
        Add one Student object to the register.
        """
        self.students.append(student)

    def __iter__(self):
        """
        Make the register directly iterable.

        Returning iter(self.students) means Python will loop over the internal
        student list whenever someone writes: for student in register
        """
        return iter(self.students)

    def __len__(self):
        """
        Let len(register) return the number of stored students.
        """
        return len(self.students)

    def load_from_csv(self, file_path):
        """
        Read student rows from a CSV file and rebuild the register.

        We clear the existing list first because this method is meant to load
        one fresh register from one file.
        """
        self.students.clear()

        # newline="" is recommended when working with the csv module so it can
        # control line endings correctly on every operating system.
        with open(file_path, "r", newline="", encoding="utf-8") as file:
            reader = csv.DictReader(file)

            # Each row is a dictionary, for example:
            # {"student_id": "S-101", "name": "Ayse Kaya", ...}
            for row in reader:
                # Skip fully empty rows so blank lines do not create broken
                # objects.
                if not any(row.values()):
                    continue

                # Convert the text values from the CSV file into the data
                # types our Student object expects.
                student = Student(
                    row["student_id"].strip(),
                    row["name"].strip(),
                    int(row["attended_lessons"]),
                    int(row["total_lessons"]),
                )

                # Store the newly created Student object in the register.
                self.add_student(student)

        return f"Loaded {len(self.students)} students from {file_path!r}."

    def average_attendance(self):
        """
        Return the average attendance percentage for the whole register.

        If there are no students yet, return 0.0 instead of crashing.
        """
        if not self.students:
            return 0.0

        total_rate = 0.0
        for student in self.students:
            total_rate += student.attendance_rate()

        return total_rate / len(self.students)

    def at_risk_students(self):
        """
        Return a list of students whose attendance is below 75%.
        """
        return [student for student in self.students if student.status() == "At Risk"]

    def save_report(self, file_path):
        """
        Export a clean attendance report to a new CSV file.

        The output file is smaller than the input file because it contains the
        calculated attendance rate and status instead of the raw lesson counts.
        """
        fieldnames = ["student_id", "name", "attendance_rate", "status"]

        with open(file_path, "w", newline="", encoding="utf-8") as file:
            writer = csv.DictWriter(file, fieldnames=fieldnames)

            # Write the first header row so spreadsheet tools know the column
            # names immediately.
            writer.writeheader()

            # Write one cleaned dictionary per student.
            for student in self.students:
                writer.writerow(student.to_report_row())

        return f"Saved attendance report to {file_path!r}."

    def summary(self):
        """
        Return a multi-line summary of the current register state.
        """
        at_risk = self.at_risk_students()

        lines = [
            "=" * 60,
            f"ATTENDANCE SUMMARY: {self.course_name}",
            "=" * 60,
            f"Total students: {len(self)}",
            f"Average attendance: {self.average_attendance():.2f}%",
            f"At-risk students: {len(at_risk)}",
        ]

        if at_risk:
            # Join the student names into one readable line.
            names = ", ".join(student.name for student in at_risk)
            lines.append(f"At-risk student names: {names}")
        else:
            lines.append("At-risk student names: None")

        return "\n".join(lines)


def build_attendance_report(register, input_file, output_file):
    """
    Run the full workflow for the user.

    The helper keeps the main script simple:
    1. load data from CSV
    2. save a new report CSV
    3. return a readable text summary
    """
    load_message = register.load_from_csv(input_file)
    save_message = register.save_report(output_file)

    return "\n".join(
        [
            load_message,
            save_message,
            "",
            register.summary(),
        ]
    )


if __name__ == "__main__":
    input_path = "q23_sample_attendance.csv"
    output_path = "q23_attendance_report.csv"

    try:
        # Create a small sample CSV file so the script can be run on its own.
        with open(input_path, "w", newline="", encoding="utf-8") as file:
            writer = csv.writer(file)
            writer.writerow(
                ["student_id", "name", "attended_lessons", "total_lessons"]
            )
            writer.writerow(["S-101", "Ayse Kaya", 18, 20])
            writer.writerow(["S-102", "Can Demir", 12, 20])
            writer.writerow(["S-103", "Zeynep Arslan", 20, 20])
            writer.writerow(["S-104", "Mert Yildiz", 7, 10])

        register = AttendanceRegister("Spoken English")
        print(build_attendance_report(register, input_path, output_path))
        print()
        print(f"Total students: {len(register)}")
        print()

        for student in register:
            print(student)

        print()
        print("At-risk students:")
        for student in register.at_risk_students():
            print(student.name)

        print()
        print("Exported CSV content:")
        with open(output_path, "r", encoding="utf-8") as file:
            print(file.read().strip())
    finally:
        # Clean up the temporary sample files so the folder stays tidy after
        # the demonstration run.
        for path in (input_path, output_path):
            if os.path.exists(path):
                os.remove(path)
