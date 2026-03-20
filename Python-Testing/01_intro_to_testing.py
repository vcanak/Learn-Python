"""
=============================================================
  INTRODUCTION TO SOFTWARE TESTING IN PYTHON
=============================================================

This module covers:
  - Why testing matters
  - Types of testing (unit, integration, E2E)
  - What makes a good test (FIRST, AAA)
  - Testing without a framework (assert)
  - Test-Driven Development (TDD) introduction
  - Reusable code to test against (Calculator, utilities)

REAL-WORLD ANALOGY:
  Think of testing like quality control in a factory.
  Before shipping a car, you test the brakes, engine,
  lights, and steering — INDIVIDUALLY (unit tests) and
  TOGETHER (integration tests). You wouldn't skip testing
  and hope for the best!

WHY THIS MATTERS:
  - Bugs found in development cost 10x less than bugs in production
  - Tests act as living documentation — they show HOW code works
  - Tests give you confidence to change code without breaking things
  - Professional developers spend 30-50% of their time writing tests
"""


# =============================================================
# SECTION 1 — WHY TEST?
# =============================================================
#
# Imagine you're building a bridge. Would you let cars drive
# across without testing if it can hold the weight? Of course not!
# Software is the same — untested code is a bridge you hope works.
#
# WITHOUT TESTS:
#   - You're afraid to change code (might break something)
#   - Bugs hide until users find them (embarrassing and expensive)
#   - You manually test the same things over and over
#   - New team members break things they don't understand
#
# WITH TESTS:
#   - Change code confidently (tests catch regressions)
#   - Bugs are caught immediately, not by users
#   - Automated testing saves hours of manual work
#   - Tests document how code should behave

print("=" * 60)
print("  SECTION 1 — WHY TEST?")
print("=" * 60)

# --- Example 1.1: A function WITHOUT tests ---
# This function looks correct, but has a subtle bug.
# Without tests, you might never notice!


def calculate_discount(price, discount_percent):
    """Calculate discounted price. Bug: no validation!"""
    return price * (1 - discount_percent / 100)


# Looks fine for normal use:
print(f"\n$100 with 20% off = ${calculate_discount(100, 20)}")

# But what about edge cases?
print(f"$100 with 150% off = ${calculate_discount(100, 150)}")
# Returns -$50! A negative price makes no sense!

print(f"$100 with -10% off = ${calculate_discount(100, -10)}")
# Returns $110! A negative discount increases the price!

# LESSON: Without tests, these bugs go unnoticed until a user
# gets a negative charge on their credit card.


# --- Example 1.2: The same function WITH validation ---
def calculate_discount_safe(price, discount_percent):
    """Calculate discounted price with proper validation."""
    if price < 0:
        raise ValueError("Price cannot be negative")
    if not 0 <= discount_percent <= 100:
        raise ValueError("Discount must be between 0 and 100")
    return round(price * (1 - discount_percent / 100), 2)


# Now let's test it manually:
try:
    calculate_discount_safe(100, 150)
except ValueError as e:
    print(f"\nCaught error: {e}")  # Good! Error caught!

print(f"Safe: $100 with 20% off = ${calculate_discount_safe(100, 20)}")


# =============================================================
# SECTION 2 — TYPES OF TESTING
# =============================================================
#
# THE TESTING PYRAMID:
#
#         /\
#        /  \        E2E Tests (few)
#       /    \       - Test the whole system
#      /------\      - Slow, expensive, brittle
#     /        \
#    / Integr.  \    Integration Tests (some)
#   /   Tests    \   - Test components together
#  /--------------\  - Medium speed
# /   Unit Tests   \ Unit Tests (many!)
# \________________/ - Test individual functions
#                    - Fast, cheap, reliable
#
# RULE OF THUMB: ~70% unit, ~20% integration, ~10% E2E

print("\n" + "=" * 60)
print("  SECTION 2 — TYPES OF TESTING")
print("=" * 60)

# --- Example 2.1: Unit Test (tests ONE function in isolation) ---
print("\n--- Unit Test Example ---")


def add(a, b):
    """Add two numbers."""
    return a + b


# Unit test: does add() work correctly?
result = add(2, 3)
assert result == 5, f"Expected 5, got {result}"
print("PASS: add(2, 3) == 5")

result = add(-1, 1)
assert result == 0, f"Expected 0, got {result}"
print("PASS: add(-1, 1) == 0")

result = add(0, 0)
assert result == 0, f"Expected 0, got {result}"
print("PASS: add(0, 0) == 0")


# --- Example 2.2: Integration Test (tests components together) ---
print("\n--- Integration Test Concept ---")


class UserDatabase:
    """Simulates a database."""

    def __init__(self):
        self.users = {}

    def add_user(self, name, email):
        self.users[email] = name

    def get_user(self, email):
        return self.users.get(email)


class EmailService:
    """Simulates sending emails."""

    def __init__(self, db):
        self.db = db
        self.sent = []

    def send_welcome(self, email):
        name = self.db.get_user(email)
        if name:
            self.sent.append(f"Welcome, {name}!")
            return True
        return False


# Integration test: do UserDatabase and EmailService work TOGETHER?
db = UserDatabase()
db.add_user("Alice", "alice@example.com")
email_service = EmailService(db)
success = email_service.send_welcome("alice@example.com")
assert success is True
assert len(email_service.sent) == 1
assert "Alice" in email_service.sent[0]
print("PASS: EmailService sends welcome to existing user")

success = email_service.send_welcome("nobody@example.com")
assert success is False
print("PASS: EmailService fails gracefully for unknown user")


# --- Example 2.3: Types comparison ---
print("\n--- Testing Types Comparison ---")
print("""
| Type        | Scope              | Speed  | Quantity |
|-------------|--------------------|--------|----------|
| Unit        | Single function    | Fast   | Many     |
| Integration | Multiple components| Medium | Some     |
| E2E         | Entire system      | Slow   | Few      |
| Manual      | Human clicking     | Slowest| Minimal  |
""")


# =============================================================
# SECTION 3 — WHAT MAKES A GOOD TEST?
# =============================================================
#
# FIRST PRINCIPLES:
#   F - Fast: Tests should run in milliseconds, not minutes
#   I - Independent: Each test should work alone, no order dependency
#   R - Repeatable: Same result every time (no randomness, no time)
#   S - Self-validating: Pass or fail, no manual checking
#   T - Timely: Written close in time to the code being tested
#
# AAA PATTERN (the structure of every good test):
#   Arrange: Set up the test data and conditions
#   Act: Call the function/method being tested
#   Assert: Check that the result is what you expected

print("=" * 60)
print("  SECTION 3 — WHAT MAKES A GOOD TEST?")
print("=" * 60)


# --- Example 3.1: AAA Pattern ---
print("\n--- AAA Pattern Example ---")


def is_even(n):
    """Check if a number is even."""
    return n % 2 == 0


# Test using AAA pattern:
# ARRANGE: prepare the input
number = 4

# ACT: call the function
result = is_even(number)

# ASSERT: check the result
assert result is True, f"Expected True for {number}"
print(f"PASS: is_even({number}) is True")


# --- Example 3.2: Good Test Names ---
# BAD test names:
#   test_1()
#   test_function()
#   test_it_works()
#
# GOOD test names (describe WHAT is being tested):
#   test_is_even_returns_true_for_even_number()
#   test_is_even_returns_false_for_odd_number()
#   test_is_even_returns_true_for_zero()
#   test_is_even_handles_negative_numbers()

print("\n--- Good Test Naming ---")
print("Format: test_<what>_<when>_<expected>")
print("Example: test_divide_by_zero_raises_error")
print("Example: test_login_with_wrong_password_returns_false")


# --- Example 3.3: Testing Edge Cases ---
print("\n--- Testing Edge Cases ---")


def divide(a, b):
    """Divide a by b. Raises ZeroDivisionError if b is 0."""
    if b == 0:
        raise ZeroDivisionError("Cannot divide by zero")
    return a / b


# Happy path (normal use):
assert divide(10, 2) == 5.0
print("PASS: divide(10, 2) == 5.0 (happy path)")

# Edge cases:
assert divide(0, 5) == 0.0
print("PASS: divide(0, 5) == 0.0 (zero numerator)")

assert divide(-10, 2) == -5.0
print("PASS: divide(-10, 2) == -5.0 (negative number)")

assert divide(1, 3) == 1 / 3
print("PASS: divide(1, 3) handles floating point")

# Error case:
try:
    divide(10, 0)
    assert False, "Should have raised ZeroDivisionError"
except ZeroDivisionError:
    print("PASS: divide(10, 0) raises ZeroDivisionError")


# --- Example 3.4: Boundary Value Testing ---
print("\n--- Boundary Value Testing ---")
# ANALOGY: If a rollercoaster requires height >= 120cm,
# test at 119 (fail), 120 (pass), and 121 (pass).


def get_grade(score):
    """Convert numeric score to letter grade."""
    if not 0 <= score <= 100:
        raise ValueError("Score must be 0-100")
    if score >= 90:
        return "A"
    elif score >= 80:
        return "B"
    elif score >= 70:
        return "C"
    elif score >= 60:
        return "D"
    return "F"


# Test boundary values (where behavior changes):
boundaries = [
    (100, "A"), (90, "A"), (89, "B"),  # A/B boundary
    (80, "B"), (79, "C"),               # B/C boundary
    (70, "C"), (69, "D"),               # C/D boundary
    (60, "D"), (59, "F"),               # D/F boundary
    (0, "F"),                            # Minimum valid
]
for score, expected in boundaries:
    result = get_grade(score)
    assert result == expected, f"get_grade({score}): {result} != {expected}"
    print(f"PASS: get_grade({score}) == '{expected}'")

# Test invalid values:
for invalid in [-1, 101, 200]:
    try:
        get_grade(invalid)
        assert False, f"Should have raised ValueError for {invalid}"
    except ValueError:
        print(f"PASS: get_grade({invalid}) raises ValueError")


# =============================================================
# SECTION 4 — TESTING WITHOUT A FRAMEWORK
# =============================================================
#
# Python has a built-in 'assert' statement that's the simplest
# way to test. But it has limitations:
#   - Stops at the FIRST failure (can't see all failures)
#   - No test discovery (must run each file manually)
#   - No setup/teardown support
#   - Poor error messages by default

print("\n" + "=" * 60)
print("  SECTION 4 — TESTING WITHOUT A FRAMEWORK")
print("=" * 60)


# --- Example 4.1: Basic assert ---
print("\n--- Basic Assert ---")


def square(n):
    return n * n


# Assert with no message (cryptic on failure):
assert square(3) == 9

# Assert with message (much better!):
assert square(4) == 16, f"Expected 16, got {square(4)}"
assert square(0) == 0, "Square of 0 should be 0"
assert square(-3) == 9, "Square of negative should be positive"
print("All square() tests passed!")


# --- Example 4.2: Building a Mini Test Runner ---
print("\n--- Mini Test Runner ---")


def run_tests(test_functions):
    """A simple test runner that runs all tests and reports results."""
    passed = 0
    failed = 0
    errors = []

    for test_fn in test_functions:
        try:
            test_fn()
            passed += 1
            print(f"  PASS: {test_fn.__name__}")
        except AssertionError as e:
            failed += 1
            errors.append((test_fn.__name__, str(e)))
            print(f"  FAIL: {test_fn.__name__}: {e}")
        except Exception as e:
            failed += 1
            errors.append((test_fn.__name__, str(e)))
            print(f"  ERROR: {test_fn.__name__}: {e}")

    print(f"\nResults: {passed} passed, {failed} failed")
    return failed == 0


# Define test functions:

def test_add_positive_numbers():
    assert add(2, 3) == 5


def test_add_negative_numbers():
    assert add(-1, -1) == -2


def test_add_zero():
    assert add(0, 0) == 0


def test_add_mixed():
    assert add(-1, 1) == 0


# Run all tests:
all_tests = [
    test_add_positive_numbers,
    test_add_negative_numbers,
    test_add_zero,
    test_add_mixed,
]
run_tests(all_tests)


# =============================================================
# SECTION 5 — TEST-DRIVEN DEVELOPMENT (TDD) INTRODUCTION
# =============================================================
#
# TDD is a development approach where you write tests FIRST,
# then write the code to make them pass.
#
# THE CYCLE:
#   1. RED:     Write a failing test
#   2. GREEN:   Write minimum code to pass
#   3. REFACTOR: Clean up the code (tests still pass)
#
# ANALOGY: Writing the exam before the textbook.
#   - The exam (tests) defines what students must know
#   - The textbook (code) is written to help them pass
#   - If you write the textbook first, you might include
#     unnecessary chapters or miss important topics

print("\n" + "=" * 60)
print("  SECTION 5 — TEST-DRIVEN DEVELOPMENT (TDD)")
print("=" * 60)

# --- TDD Example: Building is_palindrome step by step ---
print("\n--- TDD Example: is_palindrome ---")

# STEP 1 (RED): Write a test for the simplest case
# test: is_palindrome("racecar") should return True

# STEP 2 (GREEN): Write minimum code to pass


def is_palindrome(text):
    """Check if text is a palindrome (reads same forwards & backwards)."""
    # Step 2: simplest implementation
    cleaned = text.lower().replace(" ", "")
    return cleaned == cleaned[::-1]


# STEP 3: Test more cases (expanding our test suite)
test_cases = [
    ("racecar", True, "simple palindrome"),
    ("hello", False, "non-palindrome"),
    ("", True, "empty string"),
    ("a", True, "single character"),
    ("A man a plan a canal Panama", True, "phrase with spaces"),
    ("RaceCar", True, "mixed case"),
    ("ab", False, "two different chars"),
    ("aa", True, "two same chars"),
]

all_passed = True
for text, expected, description in test_cases:
    result = is_palindrome(text)
    status = "PASS" if result == expected else "FAIL"
    if result != expected:
        all_passed = False
    print(f"  {status}: is_palindrome('{text}') = {result} ({description})")

if all_passed:
    print("All TDD tests passed!")

print("""
TDD BENEFITS:
  1. You think about the API BEFORE writing code
  2. Every line of code has a purpose (to pass a test)
  3. You get instant feedback when something breaks
  4. Tests serve as documentation of requirements
  5. You end up with better-designed, more testable code
""")


# =============================================================
# SECTION 6 — CODE TO TEST AGAINST
# =============================================================
#
# These classes and functions will be used throughout the
# testing course. They're designed to be imported by other files.

print("=" * 60)
print("  SECTION 6 — CODE TO TEST AGAINST")
print("=" * 60)


class Calculator:
    """
    A calculator class for testing practice.

    Supports basic arithmetic with error handling.

    USAGE:
        calc = Calculator()
        calc.add(2, 3)       # Returns 5
        calc.divide(10, 0)   # Raises ZeroDivisionError
        calc.history          # List of past operations
    """

    def __init__(self):
        self.history = []
        self.last_result = 0

    def add(self, a, b):
        """Add two numbers."""
        result = a + b
        self._record("add", a, b, result)
        return result

    def subtract(self, a, b):
        """Subtract b from a."""
        result = a - b
        self._record("subtract", a, b, result)
        return result

    def multiply(self, a, b):
        """Multiply two numbers."""
        result = a * b
        self._record("multiply", a, b, result)
        return result

    def divide(self, a, b):
        """Divide a by b. Raises ZeroDivisionError if b is 0."""
        if b == 0:
            raise ZeroDivisionError("Cannot divide by zero")
        result = a / b
        self._record("divide", a, b, result)
        return result

    def power(self, base, exponent):
        """Raise base to exponent."""
        if exponent < 0 and base == 0:
            raise ValueError("Cannot raise 0 to negative power")
        result = base ** exponent
        self._record("power", base, exponent, result)
        return result

    def clear_history(self):
        """Clear calculation history."""
        self.history = []
        self.last_result = 0

    def _record(self, operation, a, b, result):
        """Record operation in history."""
        self.history.append({
            "operation": operation,
            "a": a, "b": b,
            "result": result
        })
        self.last_result = result


# --- Utility Functions ---

def factorial(n):
    """
    Calculate n! (n factorial).

    factorial(0) = 1
    factorial(5) = 120
    Raises ValueError for negative numbers.
    """
    if not isinstance(n, int):
        raise TypeError("n must be an integer")
    if n < 0:
        raise ValueError("n must be non-negative")
    if n <= 1:
        return 1
    result = 1
    for i in range(2, n + 1):
        result *= i
    return result


def is_prime(n):
    """
    Check if n is a prime number.

    is_prime(2) = True
    is_prime(4) = False
    is_prime(1) = False (1 is not prime)
    """
    if not isinstance(n, int):
        raise TypeError("n must be an integer")
    if n < 2:
        return False
    if n < 4:
        return True
    if n % 2 == 0 or n % 3 == 0:
        return False
    i = 5
    while i * i <= n:
        if n % i == 0 or n % (i + 2) == 0:
            return False
        i += 6
    return True


def fibonacci(n):
    """
    Return the first n Fibonacci numbers.

    fibonacci(0) = []
    fibonacci(1) = [0]
    fibonacci(5) = [0, 1, 1, 2, 3]
    """
    if not isinstance(n, int):
        raise TypeError("n must be an integer")
    if n < 0:
        raise ValueError("n must be non-negative")
    if n == 0:
        return []
    if n == 1:
        return [0]
    fibs = [0, 1]
    for _ in range(2, n):
        fibs.append(fibs[-1] + fibs[-2])
    return fibs


def celsius_to_fahrenheit(celsius):
    """Convert Celsius to Fahrenheit."""
    return celsius * 9 / 5 + 32


def fahrenheit_to_celsius(fahrenheit):
    """Convert Fahrenheit to Celsius."""
    return (fahrenheit - 32) * 5 / 9


# Quick verification that our test code works:
print("\n--- Verifying test code ---")
calc = Calculator()
assert calc.add(2, 3) == 5
print("PASS: Calculator.add(2, 3) == 5")
assert calc.subtract(10, 3) == 7
print("PASS: Calculator.subtract(10, 3) == 7")
assert calc.multiply(4, 5) == 20
print("PASS: Calculator.multiply(4, 5) == 20")
assert calc.divide(10, 2) == 5.0
print("PASS: Calculator.divide(10, 2) == 5.0")
assert calc.power(2, 3) == 8
print("PASS: Calculator.power(2, 3) == 8")
assert len(calc.history) == 5
print("PASS: Calculator tracks 5 operations in history")

assert factorial(5) == 120
print("PASS: factorial(5) == 120")
assert factorial(0) == 1
print("PASS: factorial(0) == 1")

assert is_prime(2) is True
print("PASS: is_prime(2) is True")
assert is_prime(4) is False
print("PASS: is_prime(4) is False")
assert is_prime(17) is True
print("PASS: is_prime(17) is True")

assert fibonacci(5) == [0, 1, 1, 2, 3]
print("PASS: fibonacci(5) == [0, 1, 1, 2, 3]")

assert celsius_to_fahrenheit(0) == 32
print("PASS: celsius_to_fahrenheit(0) == 32")
assert celsius_to_fahrenheit(100) == 212
print("PASS: celsius_to_fahrenheit(100) == 212")


# =============================================================
#  EXERCISES
# =============================================================
"""
EXERCISE 1 — Write Assert Tests
Write assert-based tests for a function that:
  - reverses a string
  - handles empty strings
  - handles single characters
  - handles palindromes

EXERCISE 2 — Boundary Value Tests
Write boundary value tests for a function:
  def is_valid_age(age): return 0 <= age <= 150
  Test at: -1, 0, 1, 75, 149, 150, 151

EXERCISE 3 — Mini Test Runner
Extend the run_tests() function to:
  - Show elapsed time for each test
  - Count errors separately from failures
  - Return a summary dict with counts

EXERCISE 4 — TDD Practice
Use TDD to build a function `count_vowels(text)`:
  1. Write test: count_vowels("hello") == 2
  2. Write minimum code to pass
  3. Add test: count_vowels("") == 0
  4. Add test: count_vowels("HELLO") == 2 (case insensitive)
  5. Add test: count_vowels("rhythm") == 0
  6. Refactor if needed

EXERCISE 5 — Test the Calculator
Write at least 10 assert-based tests for the Calculator class:
  - Test each operation with positive, negative, zero
  - Test divide by zero raises ZeroDivisionError
  - Test history tracking
  - Test clear_history
"""

# =============================================================
# EXERCISE SOLUTIONS
# =============================================================

print("\n" + "=" * 60)
print("  EXERCISE SOLUTIONS")
print("=" * 60)

# --- Exercise 1 Solution ---
print("\n--- Exercise 1: String Reverse Tests ---")


def reverse_string(s):
    return s[::-1]


assert reverse_string("hello") == "olleh"
assert reverse_string("") == ""
assert reverse_string("a") == "a"
assert reverse_string("racecar") == "racecar"  # palindrome
assert reverse_string("12345") == "54321"
print("All reverse_string tests passed!")

# --- Exercise 2 Solution ---
print("\n--- Exercise 2: Boundary Value Tests ---")


def is_valid_age(age):
    return isinstance(age, int) and 0 <= age <= 150


boundaries = [
    (-1, False), (0, True), (1, True),
    (75, True), (149, True), (150, True), (151, False),
]
for age, expected in boundaries:
    assert is_valid_age(age) == expected, f"Failed for age={age}"
    print(f"PASS: is_valid_age({age}) == {expected}")

# --- Exercise 4 Solution ---
print("\n--- Exercise 4: TDD count_vowels ---")


def count_vowels(text):
    return sum(1 for c in text.lower() if c in "aeiou")


assert count_vowels("hello") == 2
assert count_vowels("") == 0
assert count_vowels("HELLO") == 2
assert count_vowels("rhythm") == 0
assert count_vowels("aeiou") == 5
print("All count_vowels tests passed!")

# --- Exercise 5 Solution ---
print("\n--- Exercise 5: Calculator Tests ---")
calc = Calculator()

# Basic operations
assert calc.add(2, 3) == 5
assert calc.add(-1, -1) == -2
assert calc.add(0, 0) == 0
assert calc.subtract(10, 3) == 7
assert calc.subtract(3, 10) == -7
assert calc.multiply(3, 4) == 12
assert calc.multiply(0, 100) == 0
assert calc.divide(10, 2) == 5.0
assert calc.divide(-10, 2) == -5.0

# Exception handling
try:
    calc.divide(10, 0)
    assert False, "Should have raised"
except ZeroDivisionError:
    pass

# History
calc.clear_history()
calc.add(1, 2)
calc.multiply(3, 4)
assert len(calc.history) == 2
assert calc.last_result == 12
calc.clear_history()
assert len(calc.history) == 0
print("All Calculator tests passed!")

print("\n" + "=" * 60)
print("  END OF INTRODUCTION TO TESTING")
print("=" * 60)
