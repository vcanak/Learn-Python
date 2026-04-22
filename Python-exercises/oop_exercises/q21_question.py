"""
QUESTION 21: The Homework Submission Archive

Teacher Ece keeps student homework results in text files. Each line in a file
should look like this:

    student_name,score

But real files are not always perfect. A file might be missing, a line might
have the wrong number of commas, or a score might be written as text instead
of a number. Ece wants her program to read as much valid data as possible
without crashing.

This exercise focuses on file-related exception handling. The goal is not only
to catch errors, but also to make the program's behavior easy to understand:
what succeeded, what failed, and what always happens at the end of the file
operation.

Here is what Ece needs:

- A SubmissionArchive class with:
    - course_name
    - submissions
    - error_log
    - load_attempts
- submissions should store valid data as a dictionary:
    {student_name: score}
- error_log should store readable error messages.
- load_attempts should count how many times a file load was attempted.
- A method load_from_file(file_path) that:
    - tries to open and read the file
    - catches FileNotFoundError if the file does not exist
    - processes the file line by line
    - raises ValueError if a line does not contain exactly one comma
    - raises ValueError if the score cannot be converted to int
    - stores valid lines in submissions
    - stores invalid line messages in error_log
    - uses try / except / else / finally in a meaningful way
- A method top_student() that:
    - returns a string like:
      "Top student: Elif with 96"
    - raises ValueError if there are no valid submissions
- A method summary() that returns a multi-line string showing:
    - course name
    - number of valid submissions
    - number of logged errors
    - number of file load attempts
    - the top student if available
- Write a function archive_report(archive, file_path) that:
    - calls load_from_file(file_path)
    - prints the summary
    - prints all logged errors

Create the class and function.

Test with:
    - one existing file that includes both valid and invalid lines
    - one missing file path

Example file content:
    Elif,96
    Can,88
    BrokenLine
    Zeynep,ninety
    Mert,91

Python Concepts: FileNotFoundError, ValueError, try/except/else/finally, robust file processing
"""
