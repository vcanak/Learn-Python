"""
SOLUTION 21: The Homework Submission Archive

Why exception handling matters here:
- File operations are naturally risky because the outside world is involved.
- A file can be missing, damaged, or partially correct.
- Good exception handling lets us save the usable data and explain the bad
  parts instead of losing everything.

Purpose of this exercise:
- Show how to handle FileNotFoundError separately from line-level ValueError.
- Show a meaningful use of else and finally in file-processing code.

Simple analogy:
- A school secretary opening an envelope checks whether the envelope arrived,
  then reviews each paper inside. A few broken papers should not erase the
  valid ones, and the office should still record that the envelope was opened.

One clear approach is demonstrated below.
"""

import os


class SubmissionArchive:
    def __init__(self, course_name):
        self.course_name = course_name
        self.submissions = {}
        self.error_log = []
        self.load_attempts = 0

    def load_from_file(self, file_path):
        """
        Attempt to load one file.

        try:
            Open the file, which can fail with FileNotFoundError.
        except:
            Handle missing-file problems.
        else:
            Process the lines only if opening succeeded.
        finally:
            Record that a load attempt happened no matter what.
        """
        try:
            with open(file_path, "r", encoding="utf-8") as file:
                raw_lines = file.readlines()
        except FileNotFoundError as error:
            self.error_log.append(f"Could not open {file_path!r}: {error}")
            return f"Load failed for {file_path!r}."
        else:
            for line_number, raw_line in enumerate(raw_lines, start=1):
                line = raw_line.strip()
                if not line:
                    continue

                try:
                    parts = line.split(",")
                    if len(parts) != 2:
                        raise ValueError(
                            "Each line must contain exactly one comma."
                        )

                    student_name = parts[0].strip()
                    score_text = parts[1].strip()

                    if not student_name:
                        raise ValueError("Student name cannot be empty.")

                    score = int(score_text)
                except ValueError as error:
                    self.error_log.append(
                        f"Line {line_number} in {file_path!r} was rejected: {error}"
                    )
                else:
                    self.submissions[student_name] = score

            return f"Load completed for {file_path!r}."
        finally:
            self.load_attempts += 1

    def top_student(self):
        if not self.submissions:
            raise ValueError("There are no valid submissions.")

        student_name, score = max(
            self.submissions.items(),
            key=lambda item: item[1],
        )
        return f"Top student: {student_name} with {score}"

    def summary(self):
        lines = [
            "=" * 60,
            f"ARCHIVE SUMMARY: {self.course_name}",
            "=" * 60,
            f"Valid submissions: {len(self.submissions)}",
            f"Logged errors: {len(self.error_log)}",
            f"File load attempts: {self.load_attempts}",
        ]

        try:
            lines.append(self.top_student())
        except ValueError:
            lines.append("Top student: N/A")

        return "\n".join(lines)


def archive_report(archive, file_path):
    print("=" * 60)
    print("ARCHIVE REPORT")
    print("=" * 60)
    print(archive.load_from_file(file_path))
    print()
    print(archive.summary())
    print("-" * 60)
    if archive.error_log:
        print("Logged errors:")
        for message in archive.error_log:
            print(message)
    else:
        print("Logged errors: None")


if __name__ == "__main__":
    sample_path = "q21_sample_submissions.txt"

    try:
        with open(sample_path, "w", encoding="utf-8") as file:
            file.write("Elif,96\n")
            file.write("Can,88\n")
            file.write("BrokenLine\n")
            file.write("Zeynep,ninety\n")
            file.write("Mert,91\n")

        archive = SubmissionArchive("Python Homework")
        archive_report(archive, sample_path)

        print()
        missing_archive = SubmissionArchive("Python Homework")
        archive_report(missing_archive, "missing_submissions_file.txt")
    finally:
        if os.path.exists(sample_path):
            os.remove(sample_path)
