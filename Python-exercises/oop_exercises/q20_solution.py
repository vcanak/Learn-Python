"""
SOLUTION 20: The Quiz Score Cleaner

Why exception handling matters here:
- Real programs often receive messy input, not perfect input.
- If one bad value crashes the whole workflow, the program becomes fragile.
- Exception handling lets us separate "good data we can keep" from "bad data
  we should explain clearly."

Purpose of this exercise:
- Show how try / except / else can be used to convert input safely.
- Show the difference between catching conversion errors and raising your own
  validation errors for values that are numeric but still unacceptable.

Simple analogy:
- A teacher checking exam papers does not throw away the whole stack because
  one paper is damaged. The teacher marks that paper as problematic and keeps
  grading the rest.

One clear approach is demonstrated below.
"""


class ScoreTracker:
    def __init__(self, course_name):
        self.course_name = course_name
        self.accepted_scores = []
        self.rejected_entries = []

    def add_score(self, raw_score):
        """
        Convert, validate, and store one score safely.

        We use:
        - try: to attempt the risky conversion
        - except: to handle conversion or validation failures
        - else: to store the score only if no exception happened
        """
        try:
            score = float(raw_score)

            # Conversion succeeded, but the value may still be invalid.
            if not 0 <= score <= 100:
                raise ValueError(
                    f"Score must be between 0 and 100, got {score}."
                )
        except ValueError as error:
            message = f"Rejected {raw_score!r}: {error}"
            self.rejected_entries.append(message)
            return message
        else:
            self.accepted_scores.append(score)
            return f"Accepted {raw_score!r} as {score:.1f}."

    def average_score(self):
        if not self.accepted_scores:
            raise ValueError("No valid scores are available for averaging.")
        return sum(self.accepted_scores) / len(self.accepted_scores)

    def report(self):
        lines = [
            "=" * 60,
            f"SCORE REPORT: {self.course_name}",
            "=" * 60,
            f"Valid scores: {len(self.accepted_scores)}",
            f"Rejected entries: {len(self.rejected_entries)}",
        ]

        try:
            average = self.average_score()
        except ValueError:
            lines.append("Average score: N/A")
        else:
            lines.append(f"Average score: {average:.2f}")

        lines.append("-" * 60)
        if self.rejected_entries:
            lines.append("Rejected entry details:")
            lines.extend(self.rejected_entries)
        else:
            lines.append("Rejected entry details: None")

        return "\n".join(lines)


def process_scores(tracker, raw_scores):
    print("=" * 60)
    print("PROCESSING SCORES")
    print("=" * 60)
    for raw_score in raw_scores:
        print(tracker.add_score(raw_score))
    print()
    print(tracker.report())


if __name__ == "__main__":
    tracker = ScoreTracker("Python Basics")
    raw_scores = ["95", "88.5", "hello", "", -3, 120, "72"]

    process_scores(tracker, raw_scores)
    print()
    print(f"Average score: {tracker.average_score():.2f}")
    print(f"Accepted scores: {tracker.accepted_scores}")
