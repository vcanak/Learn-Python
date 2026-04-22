"""
QUESTION 20: The Quiz Score Cleaner

At a small coding academy, instructor Asli receives quiz scores from many
different sources. Some arrive as clean numbers, some arrive as text like
"88.5", some are empty, and some are outside the valid score range.

She does not want one bad entry to crash the whole report. Instead, she wants
the program to process every item carefully, accept the valid ones, reject the
bad ones with clear explanations, and continue working.

This exercise is about using exception handling for input conversion and
validation. The important idea is that "bad data" should be handled in a
controlled way instead of stopping the whole program unexpectedly.

Here is what Asli needs:

- A ScoreTracker class with:
    - course_name
    - accepted_scores
    - rejected_entries
- accepted_scores should store valid numeric scores.
- rejected_entries should store messages describing what went wrong.
- A method add_score(raw_score) that:
    - tries to convert raw_score to float
    - catches invalid numeric input such as "hello" or ""
    - raises ValueError if the converted score is below 0 or above 100
    - stores valid scores in accepted_scores
    - stores clear error messages in rejected_entries
    - returns a short message explaining the result
- You MUST use try / except / else inside add_score().
- A method average_score() that:
    - returns the average of accepted_scores
    - raises ValueError if there are no valid scores
- A method report() that returns a multi-line string showing:
    - the course name
    - how many valid scores were accepted
    - how many entries were rejected
    - the average score if available
    - all rejection messages
- Write a function process_scores(tracker, raw_scores) that:
    - loops through a list of raw score values
    - calls add_score() for each one
    - prints the returned message for each entry
    - prints the final report at the end

Create the class and function.

Test with:
    tracker = ScoreTracker("Python Basics")
    raw_scores = ["95", "88.5", "hello", "", -3, 120, "72"]

    process_scores(tracker, raw_scores)
    print(tracker.average_score())   # should use only valid scores
    print(tracker.accepted_scores)   # [95.0, 88.5, 72.0]

Python Concepts: try/except/else, raising ValueError, validation, safe data processing
"""
