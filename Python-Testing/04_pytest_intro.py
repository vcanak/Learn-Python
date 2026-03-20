#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
04_pytest_intro.py - Introduction to pytest

=============================================================
  PYTEST INTRODUCTION -- Modern Python Testing
=============================================================

This module introduces pytest, the most popular Python testing framework.
pytest makes testing simpler, more readable, and more powerful than unittest.

Think of the transition from unittest to pytest like going from a manual car
to an automatic: both get you there, but the automatic removes a lot of
boilerplate and lets you focus on the actual driving (testing).

NOTE: pytest is a third-party package. This file runs with or without
pytest installed. All pytest-specific code is wrapped in try/except.
unittest equivalents are always provided.

INSTALL: pip install pytest
RUN:     pytest 04_pytest_intro.py -v
   OR:   python 04_pytest_intro.py

Topics Covered:
    1. Why pytest? (comparison with unittest)
    2. Writing Tests (functions, assert, naming conventions)
    3. Fixtures (dependency injection, scope, yield, built-ins)
    4. Parametrize (data-driven testing)
    5. Markers (skip, skipif, xfail, custom)
    6. Testing Exceptions (pytest.raises)
    7. Useful Features (approx, capsys, monkeypatch, CLI flags)
    8. Exercises

Author: Python Testing Course
Date: 2026-03-19
"""

# =============================================================================
# IMPORTS
# =============================================================================

import io
import json
import math
import os
import sys
import tempfile
import unittest
from unittest.mock import patch

# Try to import pytest -- all pytest-specific code checks this flag
HAS_PYTEST = False
try:
    import pytest
    HAS_PYTEST = pytest is not None
except ImportError:
    # pytest is not installed. We still demonstrate concepts
    # and provide runnable unittest equivalents.
    pytest = None


# =============================================================================
# CODE TO TEST (used throughout all sections)
# =============================================================================

class Calculator:
    """Simple calculator for testing demonstrations."""

    def add(self, a, b):
        """Add two numbers."""
        return a + b

    def subtract(self, a, b):
        """Subtract b from a."""
        return a - b

    def multiply(self, a, b):
        """Multiply two numbers."""
        return a * b

    def divide(self, a, b):
        """Divide a by b."""
        if b == 0:
            raise ZeroDivisionError("Cannot divide by zero")
        return a / b

    def power(self, base, exponent):
        """Raise base to the power of exponent."""
        return base ** exponent


def is_palindrome(text):
    """Check if text reads the same forwards and backwards.

    Ignores case and spaces.
    """
    cleaned = text.lower().replace(" ", "")
    return cleaned == cleaned[::-1]


def fizzbuzz(n):
    """Return FizzBuzz result for a number.

    Rules:
    - Divisible by both 3 and 5: "FizzBuzz"
    - Divisible by 3 only: "Fizz"
    - Divisible by 5 only: "Buzz"
    - Otherwise: the number as a string
    """
    if n % 15 == 0:
        return "FizzBuzz"
    if n % 3 == 0:
        return "Fizz"
    if n % 5 == 0:
        return "Buzz"
    return str(n)


def is_valid_email(email):
    """Simple email validation (not production-grade).

    Checks for basic structure: local@domain.extension
    """
    if not isinstance(email, str):
        return False
    parts = email.split("@")
    if len(parts) != 2:
        return False
    local, domain = parts
    if not local or not domain:
        return False
    if "." not in domain:
        return False
    return True


def celsius_to_fahrenheit(celsius):
    """Convert Celsius to Fahrenheit."""
    return celsius * 9 / 5 + 32


def fahrenheit_to_celsius(fahrenheit):
    """Convert Fahrenheit to Celsius."""
    return (fahrenheit - 32) * 5 / 9


def calculate_bmi(weight_kg, height_m):
    """Calculate Body Mass Index."""
    if weight_kg <= 0 or height_m <= 0:
        raise ValueError("Weight and height must be positive")
    return weight_kg / (height_m ** 2)


def categorize_bmi(bmi):
    """Categorize BMI value into health categories."""
    if bmi < 18.5:
        return "underweight"
    elif bmi < 25:
        return "normal"
    elif bmi < 30:
        return "overweight"
    return "obese"


def greet(name, language="en"):
    """Greet someone in different languages."""
    greetings = {
        "en": f"Hello, {name}!",
        "tr": f"Merhaba, {name}!",
        "es": f"Hola, {name}!",
        "fr": f"Bonjour, {name}!",
        "de": f"Hallo, {name}!",
    }
    return greetings.get(language, f"Hello, {name}!")


def parse_csv_line(line):
    """Parse a comma-separated line into a list of stripped values."""
    if not line:
        raise ValueError("Empty line")
    return [val.strip() for val in line.split(",")]


def read_json_file(filepath):
    """Read and parse a JSON file."""
    with open(filepath, "r") as f:
        return json.load(f)


def write_json_file(filepath, data):
    """Write data to a JSON file with indentation."""
    with open(filepath, "w") as f:
        json.dump(data, f, indent=2)


def get_env_config():
    """Get application configuration from environment variables."""
    return {
        "host": os.environ.get("APP_HOST", "localhost"),
        "port": int(os.environ.get("APP_PORT", "8080")),
        "debug": os.environ.get(
            "APP_DEBUG", "false"
        ).lower() == "true",
    }


def print_report(items):
    """Print a formatted report to stdout and return count."""
    print("=" * 40)
    print("REPORT")
    print("=" * 40)
    for item in items:
        print(f"  - {item}")
    total = len(items)
    print(f"Total: {total} items")
    return total


def count_words_in_file(filepath):
    """Count the number of words in a text file."""
    with open(filepath, "r") as f:
        content = f.read()
    return len(content.split())


def check_password_strength(password):
    """Check password strength. Returns 'weak', 'medium', or 'strong'.

    Rules:
    - Less than 8 characters: weak
    - 8+ characters with only letters or only numbers: medium
    - 8+ characters with both letters and numbers: strong
    """
    if len(password) < 8:
        return "weak"
    has_letters = any(c.isalpha() for c in password)
    has_numbers = any(c.isdigit() for c in password)
    if has_letters and has_numbers:
        return "strong"
    return "medium"


def validate_age(age):
    """Validate an age value with detailed error messages."""
    if not isinstance(age, (int, float)):
        raise TypeError(
            f"Age must be a number, got {type(age).__name__}"
        )
    if age < 0:
        raise ValueError("Age cannot be negative")
    if age > 150:
        raise ValueError("Age cannot be greater than 150")
    return True


def print_multiplication_table(n):
    """Print multiplication table for n (1 through 5)."""
    for i in range(1, 6):
        print(f"{n} x {i} = {n * i}")


def get_greeting_style():
    """Get greeting style based on APP_STYLE environment variable.

    Possible styles: formal, casual, standard (default).
    """
    style = os.environ.get("APP_STYLE", "standard")
    greetings = {
        "formal": "Good day. How may I assist you?",
        "casual": "Hey! What's up?",
        "standard": "Hello! How can I help?",
    }
    return greetings.get(style, greetings["standard"])


# =============================================================================
# SECTION 1: WHY PYTEST?
# =============================================================================
# pytest is the most widely used Python testing framework. Here is why:
#
# 1. LESS BOILERPLATE
#    - No classes required (just plain functions!)
#    - No self.assertEqual -- just use Python's assert keyword
#    - No inheritance from unittest.TestCase needed
#
# 2. BETTER ERROR MESSAGES
#    - pytest rewrites assert statements to show detailed failure info
#    - You see the actual values, not just "AssertionError"
#
# 3. POWERFUL FEATURES
#    - Fixtures with dependency injection
#    - Parametrize for data-driven tests
#    - Markers for skipping, expected failures, etc.
#    - Rich plugin ecosystem (pytest-cov, pytest-mock, pytest-xdist)
#
# 4. BACKWARDS COMPATIBLE
#    - pytest can run unittest tests with no changes!
#
# ANALOGY: unittest is like building furniture with hand tools.
# pytest is like having power tools. Both build the same furniture,
# but one requires a lot less effort and setup.
#
# SIDE-BY-SIDE COMPARISON:
# ========================
#
# unittest style:
#   import unittest
#
#   class TestMath(unittest.TestCase):
#       def test_addition(self):
#           self.assertEqual(2 + 2, 4)
#       def test_string_contains(self):
#           self.assertIn("hello", "hello world")
#       def test_greater_than(self):
#           self.assertGreater(10, 5)
#
# pytest style:
#   def test_addition():
#       assert 2 + 2 == 4
#   def test_string_contains():
#       assert "hello" in "hello world"
#   def test_greater_than():
#       assert 10 > 5
#
# Notice:
#   - No class needed
#   - No self parameter
#   - No special assert methods -- just plain 'assert'
#   - Much shorter and more readable!
#
# COMPARISON TABLE:
# | Feature          | unittest              | pytest              |
# |------------------|-----------------------|---------------------|
# | Test function    | class + method        | just a function     |
# | Assertions       | self.assertEqual()    | plain assert        |
# | Setup/teardown   | setUp/tearDown        | fixtures            |
# | Parameterize     | subtests (limited)    | @parametrize        |
# | Plugins          | limited               | 800+ plugins        |
# | Compatibility    | built-in              | pip install pytest  |
#
# HOW TO RUN PYTEST:
# ==================
# From the command line:
#   pytest                          # Run all tests
#   pytest test_file.py             # Run tests in specific file
#   pytest test_file.py::test_func  # Run specific test function
#   pytest -v                       # Verbose output
#   pytest -x                       # Stop at first failure
#   pytest -k "keyword"             # Run tests matching keyword
#   pytest --tb=short               # Short traceback format
# =============================================================================


# =============================================================================
# SECTION 2: WRITING TESTS WITH PYTEST
# =============================================================================
# The simplest pytest test is just a function whose name starts with
# "test_" in a file whose name starts with "test_" or ends with
# "_test.py".
#
# Key rules for pytest test discovery:
#   - Files: test_*.py or *_test.py
#   - Functions: test_*
#   - Classes: Test* (no __init__)
#   - Methods: test_*
#
# The assert keyword is your only tool. pytest intercepts it and
# provides rich failure messages showing actual vs expected values.
#
# unittest assert method     ->  pytest equivalent
# ---------------------------------------------------
# assertEqual(a, b)          ->  assert a == b
# assertNotEqual(a, b)       ->  assert a != b
# assertTrue(x)              ->  assert x
# assertFalse(x)             ->  assert not x
# assertIn(a, b)             ->  assert a in b
# assertIsNone(x)            ->  assert x is None
# assertIsInstance(a, b)     ->  assert isinstance(a, b)
# assertGreater(a, b)        ->  assert a > b
# assertAlmostEqual(a, b)    ->  assert a == pytest.approx(b)
# assertRaises(E)            ->  with pytest.raises(E):
# =============================================================================


# --- pytest-style test functions ---
# These work when run with pytest. We also run them manually below
# and wrap them in unittest for `python 04_pytest_intro.py` execution.

def test_add_positive():
    """pytest style: just a function with assert."""
    calc = Calculator()
    assert calc.add(2, 3) == 5


def test_add_negative():
    """Test adding negative numbers."""
    calc = Calculator()
    assert calc.add(-1, -1) == -2


def test_add_zero():
    """Test adding zero."""
    calc = Calculator()
    assert calc.add(0, 0) == 0


def test_subtract():
    """Test subtraction."""
    calc = Calculator()
    assert calc.subtract(10, 3) == 7


def test_multiply():
    """Test multiplication."""
    calc = Calculator()
    assert calc.multiply(4, 5) == 20


def test_palindrome_true():
    """Test that palindromes are detected."""
    assert is_palindrome("racecar") is True


def test_palindrome_false():
    """Test that non-palindromes are detected."""
    assert is_palindrome("hello") is False


def test_palindrome_with_spaces():
    """Test palindrome with spaces (should be ignored)."""
    assert is_palindrome("a man a plan a canal panama") is True


# --- Run pytest-style tests manually for demonstration ---
_PYTEST_STYLE_TESTS = [
    test_add_positive,
    test_add_negative,
    test_add_zero,
    test_subtract,
    test_multiply,
    test_palindrome_true,
    test_palindrome_false,
    test_palindrome_with_spaces,
]


def _run_tests_manually():
    """Run pytest-style test functions manually."""
    passed = 0
    failed = 0
    for fn in _PYTEST_STYLE_TESTS:
        try:
            fn()
            passed += 1
        except AssertionError as e:
            failed += 1
            print(f"  FAIL: {fn.__name__}: {e}")
    return passed, failed


# --- Wrap in unittest so `python 04_pytest_intro.py` works ---

class TestPytestStyleBasics(unittest.TestCase):
    """Wrapping pytest-style tests for unittest runner.

    In a real project, you would NOT do this. You would just write
    test functions and run them with pytest. We do this here so the
    file works with both `python 04_pytest_intro.py` and
    `pytest 04_pytest_intro.py`.
    """

    def test_add_positive(self):
        test_add_positive()

    def test_add_negative(self):
        test_add_negative()

    def test_add_zero(self):
        test_add_zero()

    def test_subtract(self):
        test_subtract()

    def test_multiply(self):
        test_multiply()

    def test_palindrome_true(self):
        test_palindrome_true()

    def test_palindrome_false(self):
        test_palindrome_false()

    def test_palindrome_with_spaces(self):
        test_palindrome_with_spaces()


# =============================================================================
# SECTION 3: FIXTURES
# =============================================================================
# Fixtures are pytest's replacement for setUp/tearDown, but WAY more
# powerful. They use DEPENDENCY INJECTION -- your test function
# declares what it needs as parameters, and pytest provides it.
#
# ANALOGY: Like ordering at a restaurant.
# You do not cook your own food (create objects in each test).
# You just say "I'll have the calculator" and the fixture serves it.
# Each test only gets the ingredients it actually needs.
#
# Key concepts:
#   1. Fixtures are FUNCTIONS decorated with @pytest.fixture
#   2. Tests REQUEST fixtures by naming them as parameters
#   3. Fixtures can have SCOPE (function, class, module, session)
#   4. Fixtures can use YIELD for setup AND teardown
#   5. conftest.py makes fixtures available across test files
#
# EXAMPLE (how it looks with pytest -- will NOT run without pytest):
#
#   @pytest.fixture
#   def calc():
#       """Create a calculator for testing."""
#       return Calculator()
#
#   @pytest.fixture
#   def sample_users():
#       """Provide sample user data."""
#       return [
#           {"name": "Alice", "age": 30},
#           {"name": "Bob", "age": 25},
#       ]
#
#   def test_add(calc):        # calc is injected automatically!
#       assert calc.add(2, 3) == 5
#
#   def test_user_count(sample_users):
#       assert len(sample_users) == 2
#
# FIXTURE SCOPES:
#   @pytest.fixture(scope="function")  # New for each test (default)
#   @pytest.fixture(scope="class")     # One per test class
#   @pytest.fixture(scope="module")    # One per test file
#   @pytest.fixture(scope="session")   # Once for entire test run
#
# YIELD FIXTURES (setup + teardown in one function):
#   @pytest.fixture
#   def temp_database():
#       db = create_temp_db()       # SETUP
#       yield db                     # test runs here
#       db.drop()                    # TEARDOWN (always runs)
#
# BUILT-IN FIXTURES (some of the most useful):
#   tmp_path      -- Temporary directory (pathlib.Path)
#   tmp_path_factory -- Create multiple temp directories
#   capsys        -- Capture stdout/stderr output
#   monkeypatch   -- Temporarily modify objects, dicts, env vars
#   request       -- Information about the requesting test
#
# CONFTEST.PY:
# =============
# conftest.py is a special file for sharing fixtures across files.
# You do NOT need to import it -- pytest discovers it automatically.
#
# Directory structure:
#   tests/
#       conftest.py          <- fixtures available to ALL tests
#       test_users.py
#       test_orders.py
#       api/
#           conftest.py      <- fixtures for api/ tests only
#           test_endpoints.py
#
# Example conftest.py:
#   @pytest.fixture
#   def sample_user():
#       return {"name": "Alice", "email": "alice@example.com"}
#
#   @pytest.fixture(autouse=True)
#   def clean_env(monkeypatch):
#       """Runs for EVERY test automatically."""
#       monkeypatch.delenv("SECRET_KEY", raising=False)
# =============================================================================


class SampleData:
    """Simulates what pytest fixtures would provide."""

    @staticmethod
    def users():
        """Sample user data fixture."""
        return [
            {"name": "Alice", "age": 30, "email": "alice@example.com"},
            {"name": "Bob", "age": 25, "email": "bob@example.com"},
            {"name": "Charlie", "age": 35, "email": "charlie@test.org"},
        ]

    @staticmethod
    def products():
        """Sample product data fixture."""
        return [
            {"name": "Laptop", "price": 999.99, "stock": 10},
            {"name": "Mouse", "price": 29.99, "stock": 100},
            {"name": "Keyboard", "price": 79.99, "stock": 50},
        ]


class TestFixturesDemo(unittest.TestCase):
    """Demonstrates fixture concepts using unittest compatibility.

    In pytest, each setUp attribute would be a separate fixture
    that tests request by name as function parameters.
    """

    def setUp(self):
        """In pytest, this would be multiple @pytest.fixture functions.

        pytest equivalent:
            @pytest.fixture
            def users():
                return SampleData.users()

            @pytest.fixture
            def products():
                return SampleData.products()

            @pytest.fixture
            def calc():
                return Calculator()
        """
        self.users = SampleData.users()
        self.products = SampleData.products()
        self.calc = Calculator()

    def test_user_count(self):
        """Test that we have the right number of users."""
        assert len(self.users) == 3

    def test_user_has_required_fields(self):
        """Test that each user has name, age, and email."""
        required_fields = {"name", "age", "email"}
        for user in self.users:
            assert set(user.keys()) == required_fields

    def test_all_users_have_valid_email(self):
        """Test that all user emails pass validation."""
        for user in self.users:
            assert is_valid_email(user["email"])

    def test_product_prices_positive(self):
        """Test that all product prices are positive."""
        for product in self.products:
            assert product["price"] > 0

    def test_product_stock_non_negative(self):
        """Test that stock levels are non-negative."""
        for product in self.products:
            assert product["stock"] >= 0

    def test_calculator_available(self):
        """Test that the calculator fixture works."""
        assert self.calc.add(10, 20) == 30


class TestYieldFixtureDemo(unittest.TestCase):
    """Demonstrates yield fixture pattern (setup + teardown).

    In pytest, a yield fixture does setup before yield and
    teardown after yield:

        @pytest.fixture
        def temp_file():
            fd, path = tempfile.mkstemp()
            os.close(fd)
            yield path            # test runs here
            os.unlink(path)       # cleanup after test

        def test_write(temp_file):
            with open(temp_file, 'w') as f:
                f.write('hello')
            assert os.path.getsize(temp_file) > 0
    """

    def setUp(self):
        """Simulating yield fixture's setup phase."""
        fd, self.temp_path = tempfile.mkstemp(suffix=".txt")
        os.close(fd)

    def tearDown(self):
        """Simulating yield fixture's teardown phase."""
        if os.path.exists(self.temp_path):
            os.unlink(self.temp_path)

    def test_write_and_read_temp_file(self):
        """Test writing and reading from the temp file."""
        with open(self.temp_path, "w") as f:
            f.write("test content")

        with open(self.temp_path, "r") as f:
            content = f.read()

        assert content == "test content"

    def test_temp_file_exists(self):
        """The temp file should exist after setup."""
        assert os.path.exists(self.temp_path)

    def test_write_json_to_temp(self):
        """Test writing JSON to the temp file."""
        data = {"key": "value", "count": 42}
        with open(self.temp_path, "w") as f:
            json.dump(data, f)

        with open(self.temp_path, "r") as f:
            loaded = json.load(f)

        assert loaded == data


class TestBuiltinFixturesDemo(unittest.TestCase):
    """Demonstrates concepts behind pytest's built-in fixtures.

    BUILT-IN FIXTURE: tmp_path
    --------------------------
    Provides a pathlib.Path to a temporary directory unique to each
    test. Automatically cleaned up. No setUp/tearDown needed!

        def test_create_file(tmp_path):
            file = tmp_path / "test.txt"
            file.write_text("hello")
            assert file.read_text() == "hello"

    BUILT-IN FIXTURE: capsys
    ------------------------
    Captures stdout and stderr:

        def test_print_output(capsys):
            print("Hello, World!")
            captured = capsys.readouterr()
            assert captured.out == "Hello, World!\\n"

    BUILT-IN FIXTURE: monkeypatch
    -----------------------------
    Temporarily modifies objects, dicts, or environment variables:

        def test_custom_env(monkeypatch):
            monkeypatch.setenv("API_KEY", "test-key")
            assert os.environ["API_KEY"] == "test-key"

        def test_mock_function(monkeypatch):
            monkeypatch.setattr(time, "time", lambda: 1000.0)
            assert time.time() == 1000.0
    """

    def test_tmp_path_equivalent(self):
        """Simulating tmp_path fixture with tempfile."""
        with tempfile.TemporaryDirectory() as tmp_dir:
            filepath = os.path.join(tmp_dir, "test.txt")

            with open(filepath, "w") as f:
                f.write("hello from tmp_path equivalent")

            with open(filepath, "r") as f:
                content = f.read()

            assert content == "hello from tmp_path equivalent"

    def test_capsys_equivalent(self):
        """Simulating capsys fixture with io.StringIO.

        In pytest:
            def test_report(capsys):
                print_report(["a", "b", "c"])
                captured = capsys.readouterr()
                assert "REPORT" in captured.out
                assert "Total: 3 items" in captured.out
        """
        old_stdout = sys.stdout
        sys.stdout = buffer = io.StringIO()

        try:
            print_report(["apple", "banana", "cherry"])
            output = buffer.getvalue()
        finally:
            sys.stdout = old_stdout

        assert "REPORT" in output
        assert "apple" in output
        assert "Total: 3 items" in output

    def test_monkeypatch_equivalent(self):
        """Simulating monkeypatch fixture.

        In pytest:
            def test_config(monkeypatch):
                monkeypatch.setenv("APP_HOST", "test.server")
                monkeypatch.setenv("APP_PORT", "9090")
                monkeypatch.setenv("APP_DEBUG", "true")
                config = get_env_config()
                assert config["host"] == "test.server"
        """
        original_env = os.environ.copy()
        try:
            os.environ["APP_HOST"] = "test.server"
            os.environ["APP_PORT"] = "9090"
            os.environ["APP_DEBUG"] = "true"

            config = get_env_config()
            assert config["host"] == "test.server"
            assert config["port"] == 9090
            assert config["debug"] is True
        finally:
            os.environ.clear()
            os.environ.update(original_env)


# =============================================================================
# SECTION 4: PARAMETRIZE
# =============================================================================
# @pytest.mark.parametrize is one of pytest's BEST features.
# It lets you run the SAME test with MANY different inputs.
#
# ANALOGY: Imagine testing a vending machine. Instead of writing:
#   test_insert_quarter()
#   test_insert_dollar()
#   test_insert_five_dollars()
#
# You write ONE test and feed it different inputs:
#   @pytest.mark.parametrize("amount", [0.25, 1.00, 5.00])
#   def test_insert_money(amount):
#       machine.insert(amount)
#       assert machine.balance == amount
#
# SYNTAX:
#   @pytest.mark.parametrize("param_name", [val1, val2, ...])
#   def test_something(param_name):
#       assert function(param_name) == expected
#
#   # Multiple parameters:
#   @pytest.mark.parametrize("input_val,expected", [
#       (1, "1"),
#       (3, "Fizz"),
#       (5, "Buzz"),
#       (15, "FizzBuzz"),
#   ])
#   def test_fizzbuzz(input_val, expected):
#       assert fizzbuzz(input_val) == expected
#
# Each parameter set creates a SEPARATE test case!
# pytest -v shows each one individually.
#
# STACKING PARAMETRIZE (creates combinations):
#   @pytest.mark.parametrize("x", [1, 2])
#   @pytest.mark.parametrize("y", [10, 20])
#   def test_add(x, y):
#       assert x + y > 0
#   # This creates 4 tests: (1,10), (1,20), (2,10), (2,20)
# =============================================================================


class TestParametrizeEquivalent(unittest.TestCase):
    """Demonstrating @pytest.mark.parametrize with subtests.

    The pytest version of these tests would be MUCH shorter.
    We show the pytest version in comments.
    """

    def test_fizzbuzz_parametrized(self):
        """Test FizzBuzz with many inputs.

        pytest version:
            @pytest.mark.parametrize("n,expected", [
                (1, "1"), (3, "Fizz"), (5, "Buzz"),
                (15, "FizzBuzz"),
            ])
            def test_fizzbuzz(n, expected):
                assert fizzbuzz(n) == expected
        """
        test_cases = [
            (1, "1"),
            (2, "2"),
            (3, "Fizz"),
            (4, "4"),
            (5, "Buzz"),
            (6, "Fizz"),
            (10, "Buzz"),
            (15, "FizzBuzz"),
            (30, "FizzBuzz"),
            (7, "7"),
        ]
        for n, expected in test_cases:
            with self.subTest(n=n, expected=expected):
                self.assertEqual(fizzbuzz(n), expected)

    def test_celsius_to_fahrenheit(self):
        """Test temperature conversion with many values.

        pytest version:
            @pytest.mark.parametrize("c,f", [
                (0, 32), (100, 212), (-40, -40),
            ])
            def test_c_to_f(c, f):
                assert celsius_to_fahrenheit(c) == pytest.approx(f)
        """
        test_cases = [
            (0, 32.0),
            (100, 212.0),
            (-40, -40.0),
            (37, 98.6),
            (20, 68.0),
        ]
        for celsius, expected_f in test_cases:
            with self.subTest(celsius=celsius, expected=expected_f):
                result = celsius_to_fahrenheit(celsius)
                self.assertAlmostEqual(result, expected_f, places=1)

    def test_fahrenheit_to_celsius(self):
        """Test reverse temperature conversion."""
        test_cases = [
            (32.0, 0),
            (212.0, 100),
            (-40.0, -40),
            (98.6, 37),
        ]
        for fahrenheit, expected_c in test_cases:
            with self.subTest(fahrenheit=fahrenheit):
                result = fahrenheit_to_celsius(fahrenheit)
                self.assertAlmostEqual(result, expected_c, places=1)

    def test_email_validation_parametrized(self):
        """Test email validation with many inputs.

        pytest version:
            @pytest.mark.parametrize("email,valid", [
                ("user@example.com", True),
                ("invalid", False),
            ])
            def test_email(email, valid):
                assert is_valid_email(email) == valid
        """
        test_cases = [
            ("user@example.com", True),
            ("first.last@domain.org", True),
            ("user@sub.domain.com", True),
            ("invalid", False),
            ("@domain.com", False),
            ("user@", False),
            ("user@domain", False),
            ("", False),
            (None, False),
            (42, False),
        ]
        for email, expected_valid in test_cases:
            with self.subTest(email=email, expected=expected_valid):
                self.assertEqual(
                    is_valid_email(email), expected_valid
                )

    def test_greet_multiple_languages(self):
        """Test greeting in multiple languages.

        pytest version:
            @pytest.mark.parametrize("name,lang,expected", [
                ("Alice", "en", "Hello, Alice!"),
                ("Ahmet", "tr", "Merhaba, Ahmet!"),
            ])
            def test_greet(name, lang, expected):
                assert greet(name, lang) == expected
        """
        test_cases = [
            ("Alice", "en", "Hello, Alice!"),
            ("Ahmet", "tr", "Merhaba, Ahmet!"),
            ("Carlos", "es", "Hola, Carlos!"),
            ("Pierre", "fr", "Bonjour, Pierre!"),
            ("Hans", "de", "Hallo, Hans!"),
            ("Yuki", "jp", "Hello, Yuki!"),
        ]
        for name, lang, expected in test_cases:
            with self.subTest(name=name, lang=lang):
                self.assertEqual(greet(name, lang), expected)

    def test_palindrome_cases(self):
        """Test palindrome detection with many inputs."""
        cases = [
            ("racecar", True),
            ("hello", False),
            ("madam", True),
            ("", True),
            ("a man a plan a canal panama", True),
            ("python", False),
            ("level", True),
            ("12321", True),
            ("noon", True),
            ("testing", False),
        ]
        for text, expected in cases:
            with self.subTest(text=text):
                self.assertEqual(is_palindrome(text), expected)

    def test_bmi_calculations(self):
        """Test BMI calculation with various inputs.

        pytest version:
            @pytest.mark.parametrize("w,h,bmi", [
                (70, 1.75, 22.86),
            ])
            def test_bmi(w, h, bmi):
                assert calculate_bmi(w, h) == pytest.approx(
                    bmi, abs=0.1
                )
        """
        test_cases = [
            (70, 1.75, 22.86),
            (50, 1.70, 17.30),
            (90, 1.75, 29.39),
            (120, 1.80, 37.04),
        ]
        for weight, height, expected_bmi in test_cases:
            with self.subTest(weight=weight, height=height):
                result = calculate_bmi(weight, height)
                self.assertAlmostEqual(
                    result, expected_bmi, places=1
                )

    def test_bmi_categories(self):
        """Test BMI categorization."""
        test_cases = [
            (16.0, "underweight"),
            (18.4, "underweight"),
            (18.5, "normal"),
            (24.9, "normal"),
            (25.0, "overweight"),
            (29.9, "overweight"),
            (30.0, "obese"),
            (40.0, "obese"),
        ]
        for bmi, expected_category in test_cases:
            with self.subTest(bmi=bmi, expected=expected_category):
                self.assertEqual(
                    categorize_bmi(bmi), expected_category
                )


# =============================================================================
# SECTION 5: MARKERS
# =============================================================================
# Markers let you add metadata to tests. The most common built-in:
#
#   @pytest.mark.skip(reason="...")
#       Skip this test always. Useful for broken or unimplemented tests.
#
#   @pytest.mark.skipif(condition, reason="...")
#       Skip if a condition is true. Great for platform-specific or
#       version-specific tests.
#
#   @pytest.mark.xfail(reason="...")
#       Mark as "expected to fail." If it fails, marked "xfail"
#       (not a real failure). If it PASSES, marked "xpass".
#
#   Custom markers (defined in pytest.ini or pyproject.toml):
#       @pytest.mark.slow        # Mark tests as slow
#       @pytest.mark.integration # Mark as integration test
#       Run with: pytest -m "not slow"
#
# ANALOGY: Markers are like sticky notes on test papers:
#   - "skip" = "Do not grade this one"
#   - "skipif" = "Do not grade if student is absent"
#   - "xfail" = "This answer is wrong and we know it"
#   - Custom = "This is a bonus question"
# =============================================================================


class TestMarkersDemo(unittest.TestCase):
    """Demonstrates marker concepts using unittest equivalents.

    In pytest, these would use decorators:
        @pytest.mark.skip(reason="Not implemented yet")
        @pytest.mark.skipif(sys.platform == "win32", reason="Unix")
        @pytest.mark.xfail(reason="Known bug #123")
    """

    @unittest.skip("Demonstrating skip: feature not implemented")
    def test_skip_demo(self):
        """This test is skipped entirely.

        pytest: @pytest.mark.skip(reason="not implemented")
        """
        assert False, "This should never run"

    @unittest.skipIf(
        sys.platform == "win32",
        "This test only runs on Unix-like systems"
    )
    def test_skipif_unix_only(self):
        """Test that only runs on Unix-like systems.

        pytest:
            @pytest.mark.skipif(
                sys.platform == "win32",
                reason="Unix only"
            )
        """
        self.assertEqual(os.path.sep, "/")

    @unittest.skipUnless(
        sys.version_info >= (3, 8),
        "Requires Python 3.8+"
    )
    def test_walrus_operator(self):
        """Test Python 3.8+ walrus operator.

        pytest:
            @pytest.mark.skipif(
                sys.version_info < (3, 8),
                reason="Requires 3.8+"
            )
        """
        data = [1, 2, 3, 4, 5]
        if (n := len(data)) > 3:
            self.assertGreater(n, 3)

    @unittest.expectedFailure
    def test_expected_failure_demo(self):
        """This test is EXPECTED to fail.

        pytest: @pytest.mark.xfail(reason="Known float issue")

        Use for known bugs not yet fixed. The test suite still
        passes because the failure is "expected."
        """
        self.assertEqual(0.1 + 0.2, 0.3)

    @unittest.skipIf(
        sys.version_info < (3, 10),
        "Requires Python 3.10+"
    )
    def test_needs_python_310(self):
        """Marker for Python version requirement."""
        pass


# =============================================================================
# SECTION 6: TESTING EXCEPTIONS
# =============================================================================
# In unittest: self.assertRaises()
# In pytest:   pytest.raises()
#
# pytest.raises is more powerful because:
#   1. It is a context manager (with statement)
#   2. You can check the exception message with 'match'
#   3. You can access the exception object directly
#
# SYNTAX:
#   # Basic:
#   with pytest.raises(ValueError):
#       divide(10, 0)
#
#   # Check message with regex:
#   with pytest.raises(ValueError, match="Cannot divide"):
#       divide(10, 0)
#
#   # Access exception object:
#   with pytest.raises(ValueError) as exc_info:
#       divide(10, 0)
#   assert "zero" in str(exc_info.value)
# =============================================================================


class TestExceptionsDemo(unittest.TestCase):
    """Testing exceptions -- unittest style with pytest notes."""

    def test_divide_by_zero_raises(self):
        """Basic exception testing.

        pytest: with pytest.raises(ZeroDivisionError): ...
        """
        calc = Calculator()
        with self.assertRaises(ZeroDivisionError):
            calc.divide(10, 0)

    def test_divide_by_zero_message(self):
        """Check the exception message content.

        pytest:
            with pytest.raises(ZeroDivisionError, match="zero"):
                calc.divide(10, 0)
        """
        calc = Calculator()
        with self.assertRaises(ZeroDivisionError) as ctx:
            calc.divide(10, 0)
        self.assertIn("zero", str(ctx.exception))

    def test_empty_csv_line(self):
        """Test that empty CSV line raises ValueError."""
        with self.assertRaises(ValueError) as ctx:
            parse_csv_line("")
        self.assertIn("Empty", str(ctx.exception))

    def test_bmi_negative_weight(self):
        """Test that negative weight raises ValueError.

        pytest:
            with pytest.raises(ValueError, match="positive"):
                calculate_bmi(-70, 1.75)
        """
        with self.assertRaises(ValueError) as ctx:
            calculate_bmi(-70, 1.75)
        self.assertIn("positive", str(ctx.exception))

    def test_bmi_zero_height(self):
        """Test that zero height raises ValueError."""
        with self.assertRaises(ValueError):
            calculate_bmi(70, 0)

    def test_no_exception_on_valid_input(self):
        """Verify no exception for valid inputs."""
        calc = Calculator()
        try:
            result = calc.divide(10, 3)
            self.assertAlmostEqual(result, 3.333, places=2)
        except Exception as e:
            self.fail(f"Unexpected exception: {e}")

    def test_validate_age_type_error(self):
        """Test that wrong type raises TypeError."""
        with self.assertRaises(TypeError) as ctx:
            validate_age("twenty")
        self.assertIn("must be a number", str(ctx.exception))

    def test_validate_age_negative(self):
        """Test that negative age raises ValueError."""
        with self.assertRaises(ValueError) as ctx:
            validate_age(-5)
        self.assertIn("cannot be negative", str(ctx.exception))

    def test_validate_age_too_old(self):
        """Test that unrealistic age raises ValueError."""
        with self.assertRaises(ValueError) as ctx:
            validate_age(200)
        self.assertIn("cannot be greater than 150", str(ctx.exception))


# =============================================================================
# SECTION 7: USEFUL FEATURES
# =============================================================================
# This section covers several pytest features that make testing easier.
#
# 7.1 pytest.approx -- Floating point comparison
# 7.2 capsys -- Capture stdout/stderr
# 7.3 monkeypatch -- Temporarily modify objects
# 7.4 Command-line flags (-x, -k, --tb, -v, etc.)
# =============================================================================


# --- 7.1 pytest.approx ---

class TestApproxDemo(unittest.TestCase):
    """pytest.approx makes floating point comparison easy.

    Without pytest.approx:
        assert 0.1 + 0.2 == 0.3  # FAILS! (floating point)

    With pytest.approx:
        assert 0.1 + 0.2 == pytest.approx(0.3)  # PASSES!
        assert 0.1 + 0.2 == pytest.approx(0.3, abs=1e-10)

    Also works with sequences:
        assert [0.1+0.2, 0.2+0.4] == pytest.approx([0.3, 0.6])
    """

    def test_floating_point_problem(self):
        """The classic floating point problem."""
        result = 0.1 + 0.2
        # They are NOT exactly equal in floating point!
        self.assertNotEqual(result, 0.3)
        # But they are close enough for practical purposes
        self.assertAlmostEqual(result, 0.3, places=10)

    def test_approx_with_pytest(self):
        """Use pytest.approx if available."""
        if HAS_PYTEST:
            assert 0.1 + 0.2 == pytest.approx(0.3)
            assert math.pi == pytest.approx(3.14159, abs=1e-4)
            assert [0.1 + 0.2, 0.2 + 0.4] == pytest.approx(
                [0.3, 0.6]
            )
        else:
            self.assertAlmostEqual(0.1 + 0.2, 0.3, places=10)
            self.assertAlmostEqual(math.pi, 3.14159, places=4)

    def test_temperature_conversions_approx(self):
        """Practical floating point comparison."""
        conversions = [
            (0, 32.0),
            (100, 212.0),
            (37, 98.6),
        ]
        for celsius, expected_f in conversions:
            with self.subTest(celsius=celsius):
                result = celsius_to_fahrenheit(celsius)
                self.assertAlmostEqual(result, expected_f, places=1)


# --- 7.2 capsys equivalent ---

class TestCapsysDemo(unittest.TestCase):
    """Demonstrating output capture (capsys equivalent).

    pytest capsys:
        def test_greeting(capsys):
            print("Hello!")
            captured = capsys.readouterr()
            assert captured.out == "Hello!\\n"
            assert captured.err == ""
    """

    def test_print_report_output(self):
        """Capture and verify printed output."""
        with patch("sys.stdout", new_callable=io.StringIO) as out:
            result = print_report(["Task A", "Task B", "Task C"])

        output = out.getvalue()
        self.assertIn("REPORT", output)
        self.assertIn("Task A", output)
        self.assertIn("Task B", output)
        self.assertIn("Task C", output)
        self.assertIn("Total: 3 items", output)
        self.assertEqual(result, 3)

    def test_print_report_empty(self):
        """Test report with no items."""
        with patch("sys.stdout", new_callable=io.StringIO) as out:
            result = print_report([])

        output = out.getvalue()
        self.assertIn("Total: 0 items", output)
        self.assertEqual(result, 0)

    def test_multiplication_table_output(self):
        """Test multiplication table output capture."""
        with patch("sys.stdout", new_callable=io.StringIO) as out:
            print_multiplication_table(3)

        output = out.getvalue()
        self.assertIn("3 x 1 = 3", output)
        self.assertIn("3 x 5 = 15", output)


# --- 7.3 monkeypatch equivalent ---

class TestMonkeypatchDemo(unittest.TestCase):
    """Demonstrating monkeypatch concepts.

    monkeypatch methods:
        monkeypatch.setenv("KEY", "value")
        monkeypatch.delenv("KEY", raising=False)
        monkeypatch.setattr(obj, "attr", value)
        monkeypatch.setitem(dict_obj, "key", value)
        monkeypatch.chdir(path)

    All changes are automatically reverted after the test!

    pytest example:
        def test_config(monkeypatch):
            monkeypatch.setenv("APP_HOST", "production.server")
            monkeypatch.setenv("APP_PORT", "443")
            config = get_env_config()
            assert config["host"] == "production.server"
    """

    def test_env_config_defaults(self):
        """Test default config when no env vars are set."""
        saved = {}
        for key in ["APP_HOST", "APP_PORT", "APP_DEBUG"]:
            saved[key] = os.environ.pop(key, None)

        try:
            config = get_env_config()
            self.assertEqual(config["host"], "localhost")
            self.assertEqual(config["port"], 8080)
            self.assertFalse(config["debug"])
        finally:
            for key, value in saved.items():
                if value is not None:
                    os.environ[key] = value

    def test_env_config_custom(self):
        """Test config with custom env vars."""
        saved = {}
        for key in ["APP_HOST", "APP_PORT", "APP_DEBUG"]:
            saved[key] = os.environ.get(key)

        try:
            os.environ["APP_HOST"] = "api.example.com"
            os.environ["APP_PORT"] = "3000"
            os.environ["APP_DEBUG"] = "true"

            config = get_env_config()
            self.assertEqual(config["host"], "api.example.com")
            self.assertEqual(config["port"], 3000)
            self.assertTrue(config["debug"])
        finally:
            for key, value in saved.items():
                if value is not None:
                    os.environ[key] = value
                else:
                    os.environ.pop(key, None)


# --- 7.4 Command-line flags reference ---

class TestCommandLineFlagsReference(unittest.TestCase):
    """Documents useful pytest CLI flags.

    BASIC RUNNING:
        pytest                          # Run all tests
        pytest test_file.py             # Specific file
        pytest test_file.py::test_func  # Specific function
        pytest test_file.py::TestClass  # Specific class

    CONTROLLING OUTPUT:
        pytest -v              # Verbose: show each test name
        pytest -vv             # Extra verbose
        pytest -q              # Quiet: minimal output
        pytest --tb=short      # Short traceback on failure
        pytest --tb=long       # Full traceback
        pytest --tb=line       # One line per failure
        pytest --tb=no         # No traceback

    CONTROLLING EXECUTION:
        pytest -x              # Stop at first failure
        pytest --maxfail=3     # Stop after 3 failures
        pytest -k "keyword"    # Run tests matching keyword
        pytest -k "not slow"   # Exclude matching tests
        pytest -m "marker"     # Run by marker

    USEFUL PLUGINS:
        pytest --cov=pkg       # Coverage (pytest-cov)
        pytest -n 4            # Parallel (pytest-xdist)
        pytest --durations=10  # Show 10 slowest tests
    """

    def test_reference_exists(self):
        """This test exists so the class is not empty."""
        self.assertTrue(True)


# =============================================================================
# SECTION 8: JSON FILE TESTING DEMO
# =============================================================================
# Practical example combining fixtures, temp files, and assertions.
# =============================================================================


class TestJsonFileOperations(unittest.TestCase):
    """Test JSON file reading and writing.

    In pytest with fixtures:
        @pytest.fixture
        def sample_data():
            return {"users": [{"name": "Alice"}]}

        @pytest.fixture
        def json_file(tmp_path, sample_data):
            file = tmp_path / "data.json"
            file.write_text(json.dumps(sample_data))
            return file

        def test_read(json_file, sample_data):
            result = read_json_file(str(json_file))
            assert result == sample_data
    """

    def setUp(self):
        self.sample_data = {
            "users": [
                {"name": "Alice", "role": "admin"},
                {"name": "Bob", "role": "user"},
            ],
            "version": "1.0",
        }
        fd, self.temp_path = tempfile.mkstemp(suffix=".json")
        os.close(fd)

    def tearDown(self):
        if os.path.exists(self.temp_path):
            os.unlink(self.temp_path)

    def test_write_and_read_json(self):
        """Test writing JSON and reading it back."""
        write_json_file(self.temp_path, self.sample_data)
        result = read_json_file(self.temp_path)
        self.assertEqual(result, self.sample_data)

    def test_json_preserves_structure(self):
        """Test that nested structure is preserved."""
        write_json_file(self.temp_path, self.sample_data)
        result = read_json_file(self.temp_path)

        self.assertIn("users", result)
        self.assertEqual(len(result["users"]), 2)
        self.assertEqual(result["users"][0]["name"], "Alice")
        self.assertEqual(result["users"][1]["role"], "user")

    def test_empty_json_object(self):
        """Test with empty JSON object."""
        write_json_file(self.temp_path, {})
        result = read_json_file(self.temp_path)
        self.assertEqual(result, {})

    def test_json_with_various_types(self):
        """Test JSON with different data types."""
        data = {
            "string": "hello",
            "number": 42,
            "float": 3.14,
            "boolean": True,
            "null": None,
            "list": [1, 2, 3],
            "nested": {"key": "value"},
        }
        write_json_file(self.temp_path, data)
        result = read_json_file(self.temp_path)
        self.assertEqual(result, data)


# =============================================================================
# SECTION 9: EXERCISES
# =============================================================================
# Practice these to solidify your pytest knowledge!
# Even though we run them with unittest, think about how you
# would write them in pure pytest style.
# =============================================================================


# Exercise 1: Test Password Strength with Parametrize
# Test check_password_strength() with many inputs.
#
# pytest version:
#   @pytest.mark.parametrize("password,expected", [
#       ("abc", "weak"),
#       ("abcdefgh", "medium"),
#       ("abc12345", "strong"),
#   ])
#   def test_password(password, expected):
#       assert check_password_strength(password) == expected

class TestExercise1(unittest.TestCase):
    """Exercise 1: Test password strength."""

    def test_password_strength_parametrized(self):
        test_cases = [
            ("", "weak"),
            ("abc", "weak"),
            ("1234567", "weak"),
            ("abcdefgh", "medium"),
            ("12345678", "medium"),
            ("ABCDEFGH", "medium"),
            ("abc12345", "strong"),
            ("Hello123", "strong"),
            ("pass1word", "strong"),
        ]
        for password, expected in test_cases:
            with self.subTest(password=password):
                self.assertEqual(
                    check_password_strength(password), expected
                )


# Exercise 2: Test Word Count with Temp Files
# Test count_words_in_file() using temporary files.
#
# pytest version:
#   def test_word_count(tmp_path):
#       file = tmp_path / "text.txt"
#       file.write_text("hello world foo bar")
#       assert count_words_in_file(str(file)) == 4

class TestExercise2(unittest.TestCase):
    """Exercise 2: Test word counting with temp files."""

    def test_count_words_basic(self):
        with tempfile.NamedTemporaryFile(
            mode="w", suffix=".txt", delete=False
        ) as f:
            f.write("hello world foo bar baz")
            temp_path = f.name
        self.addCleanup(os.unlink, temp_path)

        result = count_words_in_file(temp_path)
        self.assertEqual(result, 5)

    def test_count_words_empty_file(self):
        with tempfile.NamedTemporaryFile(
            mode="w", suffix=".txt", delete=False
        ) as f:
            f.write("")
            temp_path = f.name
        self.addCleanup(os.unlink, temp_path)

        result = count_words_in_file(temp_path)
        self.assertEqual(result, 0)

    def test_count_words_multiline(self):
        content = "line one\nline two\nline three"
        with tempfile.NamedTemporaryFile(
            mode="w", suffix=".txt", delete=False
        ) as f:
            f.write(content)
            temp_path = f.name
        self.addCleanup(os.unlink, temp_path)

        result = count_words_in_file(temp_path)
        self.assertEqual(result, 6)


# Exercise 3: Test Exception Messages
# Test validate_age() for both exception type AND message.
#
# pytest version:
#   def test_age_type():
#       with pytest.raises(TypeError, match="must be a number"):
#           validate_age("twenty")

class TestExercise3(unittest.TestCase):
    """Exercise 3: Test exceptions with message checking."""

    def test_valid_ages(self):
        test_cases = [0, 1, 25, 100, 150]
        for age in test_cases:
            with self.subTest(age=age):
                self.assertTrue(validate_age(age))

    def test_type_error_on_string(self):
        with self.assertRaises(TypeError) as ctx:
            validate_age("twenty")
        self.assertIn("must be a number", str(ctx.exception))
        self.assertIn("str", str(ctx.exception))

    def test_negative_age(self):
        with self.assertRaises(ValueError) as ctx:
            validate_age(-5)
        self.assertIn("cannot be negative", str(ctx.exception))

    def test_too_old(self):
        with self.assertRaises(ValueError) as ctx:
            validate_age(200)
        self.assertIn(
            "cannot be greater than 150", str(ctx.exception)
        )


# Exercise 4: Test Output Capture
# Test print_multiplication_table() by capturing stdout.
#
# pytest version:
#   def test_table(capsys):
#       print_multiplication_table(3)
#       captured = capsys.readouterr()
#       assert "3 x 1 = 3" in captured.out

class TestExercise4(unittest.TestCase):
    """Exercise 4: Capture and verify printed output."""

    def test_multiplication_table_for_three(self):
        with patch("sys.stdout", new_callable=io.StringIO) as out:
            print_multiplication_table(3)

        output = out.getvalue()
        self.assertIn("3 x 1 = 3", output)
        self.assertIn("3 x 2 = 6", output)
        self.assertIn("3 x 3 = 9", output)
        self.assertIn("3 x 4 = 12", output)
        self.assertIn("3 x 5 = 15", output)

    def test_multiplication_table_for_one(self):
        with patch("sys.stdout", new_callable=io.StringIO) as out:
            print_multiplication_table(1)

        output = out.getvalue()
        lines = output.strip().split("\n")
        self.assertEqual(len(lines), 5)
        self.assertIn("1 x 1 = 1", output)
        self.assertIn("1 x 5 = 5", output)

    def test_multiplication_table_for_zero(self):
        with patch("sys.stdout", new_callable=io.StringIO) as out:
            print_multiplication_table(0)

        output = out.getvalue()
        self.assertIn("0 x 1 = 0", output)
        self.assertIn("0 x 5 = 0", output)


# Exercise 5: Test Environment-Dependent Code
# Test get_greeting_style() by modifying environment.
#
# pytest version:
#   def test_formal(monkeypatch):
#       monkeypatch.setenv("APP_STYLE", "formal")
#       assert get_greeting_style() == "Good day. ..."

class TestExercise5(unittest.TestCase):
    """Exercise 5: Test environment-dependent greeting."""

    def _with_env(self, env_dict, test_func):
        """Helper to run test_func with modified environment."""
        saved = {}
        for key in list(env_dict.keys()) + ["APP_STYLE"]:
            saved[key] = os.environ.get(key)

        try:
            os.environ.pop("APP_STYLE", None)
            for key, value in env_dict.items():
                os.environ[key] = value
            test_func()
        finally:
            for key, value in saved.items():
                if value is not None:
                    os.environ[key] = value
                else:
                    os.environ.pop(key, None)

    def test_formal_greeting(self):
        def check():
            result = get_greeting_style()
            self.assertEqual(
                result, "Good day. How may I assist you?"
            )
        self._with_env({"APP_STYLE": "formal"}, check)

    def test_casual_greeting(self):
        def check():
            result = get_greeting_style()
            self.assertEqual(result, "Hey! What's up?")
        self._with_env({"APP_STYLE": "casual"}, check)

    def test_default_greeting(self):
        def check():
            result = get_greeting_style()
            self.assertEqual(result, "Hello! How can I help?")
        self._with_env({}, check)

    def test_unknown_style_falls_back(self):
        def check():
            result = get_greeting_style()
            self.assertEqual(result, "Hello! How can I help?")
        self._with_env({"APP_STYLE": "unknown_xyz"}, check)


# Exercise 5b: Withdraw function tests (bonus)

class TestWithdraw(unittest.TestCase):
    """Bonus exercise: Test a withdraw function."""

    @staticmethod
    def withdraw(balance, amount):
        """Withdraw money from a balance."""
        if amount < 0:
            raise ValueError("Negative amount")
        if amount > balance:
            raise ValueError("Insufficient funds")
        return balance - amount

    def test_successful_withdrawal(self):
        self.assertEqual(self.withdraw(100, 30), 70)

    def test_withdraw_all(self):
        self.assertEqual(self.withdraw(100, 100), 0)

    def test_negative_amount(self):
        with self.assertRaises(ValueError):
            self.withdraw(100, -10)

    def test_insufficient_funds(self):
        with self.assertRaises(ValueError):
            self.withdraw(50, 100)

    def test_zero_withdrawal(self):
        self.assertEqual(self.withdraw(100, 0), 100)


# =============================================================================
# SUMMARY
# =============================================================================
#
# What we covered in this module:
#
# 1. WHY PYTEST?
#    - Less boilerplate (no classes, just functions)
#    - Better error messages (assert rewriting)
#    - Plain 'assert' instead of self.assertEqual, etc.
#    - Backwards compatible with unittest
#
# 2. WRITING TESTS
#    - Function names start with test_
#    - File names start with test_ or end with _test
#    - Just use 'assert' for all checks
#
# 3. FIXTURES
#    - @pytest.fixture decorator
#    - Dependency injection via function parameters
#    - Scopes: function, class, module, session
#    - yield fixtures for setup + teardown
#    - conftest.py for sharing fixtures
#    - Built-in: tmp_path, capsys, monkeypatch
#
# 4. PARAMETRIZE
#    - @pytest.mark.parametrize for data-driven tests
#    - One test function, many input/output pairs
#    - Each parameter set = separate test case
#    - Stacking @parametrize creates combinations
#
# 5. MARKERS
#    - @pytest.mark.skip -- always skip
#    - @pytest.mark.skipif -- conditional skip
#    - @pytest.mark.xfail -- expected failure
#    - Custom markers for filtering (pytest -m "marker")
#
# 6. TESTING EXCEPTIONS
#    - with pytest.raises(ExceptionType):
#    - match= parameter for message checking
#    - Access exception via exc_info.value
#
# 7. USEFUL FEATURES
#    - pytest.approx for floating point comparison
#    - capsys for capturing stdout/stderr
#    - monkeypatch for temporary modifications
#    - CLI flags: -x, -k, --tb, -v, -q, --durations
#
# NEXT STEPS:
#    - Install pytest: pip install pytest
#    - Run: pytest 04_pytest_intro.py -v
#    - Explore plugins: pytest-cov, pytest-mock, pytest-xdist
#    - Read the docs: https://docs.pytest.org/
# =============================================================================


if __name__ == "__main__":
    # First, run the pytest-style test functions manually to demonstrate
    # how they work without needing pytest installed:
    print("Running pytest-style tests manually...")
    passed, failed = _run_tests_manually()
    print(f"  {passed} passed, {failed} failed\n")

    # Then run the full unittest suite:
    #   python 04_pytest_intro.py     (unittest runner)
    #   pytest 04_pytest_intro.py     (pytest runner)
    unittest.main()
