# Exercise 2: Student Grade Tracker
#
# PROBLEM SUMMARY:
# Create a Student class that tracks each student's name and grade, while
# also maintaining class-level lists of ALL names and ALL grades. Provide
# class methods to list names, list grades, and calculate the average.
#
# KEY CONCEPTS COVERED:
# - Class attributes vs instance attributes (revisited from Week 3)
# - @classmethod — methods that receive the CLASS (cls) instead of an instance
# - zip() — iterating over two lists in parallel
# - Automatic registration inside __init__
# - The _ (underscore) variable convention for unused loop variables
# ============================================================================


class Student:
    # CLASS-LEVEL LISTS — shared across every Student instance.
    # Every time a new Student is created, its data is appended here.
    names = []
    grades = []

    def __init__(self, name, grade):
        # INSTANCE ATTRIBUTES — belong to this specific student only.
        self.name = name
        self.grade = grade

        # AUTO-REGISTER: immediately add this student's data to the
        # class-level lists. This way the caller does not need to
        # remember to call a separate method (compare with Week 3 Q2
        # where add_employee() was a separate step).
        Student.names.append(name)
        Student.grades.append(grade)

    # ------------------------------------------------------------------
    # @classmethod: the first parameter is 'cls' (the class itself),
    # NOT 'self' (an instance). You call these on the CLASS:
    #     Student.list_names()
    # You CAN also call them on an instance, but it is less common.
    #
    # WHY use @classmethod here?
    # These methods operate on class-level data (names, grades) and do
    # not need any particular instance. Using @classmethod makes that
    # intent explicit and gives us access to cls.names / cls.grades.
    # ------------------------------------------------------------------

    @classmethod
    def list_names(cls):
        """Print every student name, one per line."""
        print("All students:")
        for name in cls.names:
            print(name)

    @classmethod
    def list_grades(cls):
        """Print every student with their grade."""
        print("\nStudents with grades:")
        # zip() pairs up elements from two iterables:
        #   zip(["A","B"], [85, 92]) => [("A",85), ("B",92)]
        # This lets us loop through names and grades together.
        for name, grade in zip(cls.names, cls.grades):
            print(f"{name}: {grade}")

    @classmethod
    def average_grade(cls):
        """Calculate and print the average of all grades."""
        # sum(cls.grades) adds up every grade.
        # len(cls.grades) counts how many grades there are.
        # Dividing gives the arithmetic mean.
        #
        # NOTE: If len(cls.grades) is 0 this would raise ZeroDivisionError.
        # In this exercise the user always enters at least 1 student.
        avg = sum(cls.grades) / len(cls.grades)
        print(f"\nAverage grade: {avg}")


# ============================================================================
# MAIN CODE
# ============================================================================

# Ask how many students to add
n = int(input("How many students? "))

for _ in range(n):
    # The underscore '_' is a Python convention meaning "I don't need this
    # loop variable." We only care about repeating 'n' times.
    name = input("Name: ")
    grade = float(input("Grade: "))

    # Creating the Student instance is enough — __init__ auto-registers
    # the name and grade into the class-level lists.
    Student(name, grade)

# Call the class methods to display results
Student.list_names()
Student.list_grades()
Student.average_grade()


# ============================================================================
# ALTERNATIVE APPROACH 1 — Store Student objects instead of parallel lists
# ============================================================================
# Parallel lists (names[], grades[]) can get out of sync. A more robust
# pattern stores the objects themselves:
#
#   class Student:
#       registry = []          # stores Student objects, not just names
#
#       def __init__(self, name, grade):
#           self.name = name
#           self.grade = grade
#           Student.registry.append(self)
#
#       @classmethod
#       def list_names(cls):
#           for s in cls.registry:
#               print(s.name)
#
#       @classmethod
#       def average_grade(cls):
#           total = sum(s.grade for s in cls.registry)
#           print(total / len(cls.registry))
#
# This way each Student object is the single source of truth.
#
# ============================================================================
# ALTERNATIVE APPROACH 2 — Using @staticmethod instead of @classmethod
# ============================================================================
# A @staticmethod does NOT receive cls or self. It behaves like a plain
# function that lives inside the class namespace:
#
#   @staticmethod
#   def list_names():
#       for name in Student.names:
#           print(name)
#
# The trade-off: @staticmethod must hard-code the class name (Student),
# while @classmethod uses cls, which works correctly with inheritance.
# When in doubt, prefer @classmethod for methods that access class data.
#
# ============================================================================
# ALTERNATIVE APPROACH 3 — Guard against empty input
# ============================================================================
# To avoid ZeroDivisionError in average_grade():
#
#   @classmethod
#   def average_grade(cls):
#       if not cls.grades:
#           print("No grades to average.")
#           return
#       avg = sum(cls.grades) / len(cls.grades)
#       print(f"Average grade: {avg}")
#
# ============================================================================
# COMMON MISTAKES TO AVOID
# ============================================================================
# 1. Forgetting to convert input to float/int. grade = input("Grade: ")
#    gives you a STRING. Arithmetic on strings will fail or produce
#    unexpected results.
#
# 2. Storing the Student instance in a variable you never use is fine.
#    Writing Student(name, grade) without assigning it still runs __init__
#    and registers the student.
#
# 3. Confusing @classmethod and @staticmethod:
#    - @classmethod receives 'cls' (the class) — use when you need class data.
#    - @staticmethod receives nothing extra — use for utility functions.
#
# BEGINNER TIP:
# Try adding a method that finds the student with the highest grade.
# Hint: use max() with a key function, or zip names and grades together.
