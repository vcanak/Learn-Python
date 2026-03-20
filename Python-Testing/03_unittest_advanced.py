"""
=============================================================
  UNITTEST ADVANCED — Mocking, Patches, and Patterns
=============================================================

This module covers:
  - Test fixtures deep dive (execution order)
  - Mocking with unittest.mock (Mock, MagicMock)
  - patch decorator and context manager
  - Testing with temporary files
  - Subtests for parameterized testing
  - Test suites and runners
  - Testing patterns (generators, decorators, etc.)

REAL-WORLD ANALOGY:
  Mocking is like using a crash test dummy instead of a real
  person. You don't need a real database, real API, or real
  email service to test YOUR code. You just need something
  that LOOKS like the real thing and responds predictably.

WHY MOCKING?
  - Tests run FAST (no network, no database)
  - Tests are RELIABLE (no external service outages)
  - Tests are ISOLATED (test YOUR code, not dependencies)
  - Tests are DETERMINISTIC (same result every time)
"""

import unittest
import os
import json
import tempfile
from unittest.mock import (
    Mock, MagicMock, patch, mock_open, call
)


# =============================================================
# CODE TO TEST
# =============================================================

class WeatherService:
    """Simulates an external weather API client."""

    def get_temperature(self, city):
        """In real code, this would call an API."""
        raise NotImplementedError("Would call external API")

    def get_forecast(self, city, days=5):
        """Get multi-day forecast."""
        raise NotImplementedError("Would call external API")


class WeatherReporter:
    """Uses WeatherService to generate reports."""

    def __init__(self, service):
        self.service = service

    def daily_report(self, city):
        """Generate a daily weather report."""
        temp = self.service.get_temperature(city)
        if temp > 30:
            return f"{city}: {temp}C - Hot! Stay hydrated."
        elif temp > 20:
            return f"{city}: {temp}C - Pleasant day."
        elif temp > 10:
            return f"{city}: {temp}C - Cool, bring a jacket."
        else:
            return f"{city}: {temp}C - Cold! Bundle up."

    def is_good_for_picnic(self, city):
        temp = self.service.get_temperature(city)
        return 18 <= temp <= 28


class FileProcessor:
    """Processes data from files."""

    def read_config(self, filepath):
        """Read a JSON config file."""
        with open(filepath, "r") as f:
            return json.load(f)

    def count_lines(self, filepath):
        """Count lines in a file."""
        with open(filepath, "r") as f:
            return len(f.readlines())


class UserManager:
    """Manages users with external database."""

    def __init__(self, db):
        self.db = db

    def create_user(self, name, email):
        if not name or not email:
            raise ValueError("Name and email required")
        if "@" not in email:
            raise ValueError("Invalid email")
        user_id = self.db.insert("users", {
            "name": name, "email": email
        })
        return user_id

    def get_user(self, user_id):
        return self.db.find("users", user_id)

    def delete_user(self, user_id):
        user = self.db.find("users", user_id)
        if not user:
            raise ValueError(f"User {user_id} not found")
        self.db.delete("users", user_id)
        return True


# =============================================================
# SECTION 1 — TEST FIXTURES DEEP DIVE
# =============================================================
#
# Execution order:
#   setUpModule()        → once per module
#     setUpClass()       → once per class
#       setUp()          → before each test
#         test_method()  → the actual test
#       tearDown()       → after each test
#     tearDownClass()    → once per class
#   tearDownModule()     → once per module


class TestFixtureOrder(unittest.TestCase):
    """Demonstrates fixture execution order."""

    order_log = []

    @classmethod
    def setUpClass(cls):
        cls.order_log.append("setUpClass")

    @classmethod
    def tearDownClass(cls):
        cls.order_log.append("tearDownClass")
        # Verify the order was correct
        expected = [
            "setUpClass",
            "setUp", "test_a", "tearDown",
            "setUp", "test_b", "tearDown",
            "tearDownClass"
        ]
        assert cls.order_log == expected, (
            f"Order mismatch!\n"
            f"Expected: {expected}\n"
            f"Got:      {cls.order_log}"
        )

    def setUp(self):
        self.order_log.append("setUp")

    def tearDown(self):
        self.order_log.append("tearDown")

    def test_a(self):
        """Tests run in alphabetical order."""
        self.order_log.append("test_a")

    def test_b(self):
        self.order_log.append("test_b")


class TestAddCleanup(unittest.TestCase):
    """
    addCleanup registers functions to run after tearDown.
    Useful when setup might partially fail.
    """

    def test_with_cleanup(self):
        # Create a temp file
        tmp = tempfile.NamedTemporaryFile(delete=False)
        tmp_path = tmp.name
        tmp.close()

        # Register cleanup — runs even if test fails!
        self.addCleanup(os.unlink, tmp_path)

        # Write test data
        with open(tmp_path, "w") as f:
            f.write("test data")

        # Verify
        with open(tmp_path, "r") as f:
            self.assertEqual(f.read(), "test data")

        # tmp_path will be deleted by addCleanup


# =============================================================
# SECTION 2 — MOCKING WITH unittest.mock
# =============================================================
#
# Mock() creates a fake object that:
#   - Accepts any method call
#   - Returns Mock objects for any attribute
#   - Records all calls for later inspection
#
# MagicMock() is Mock + magic methods (__len__, __str__, etc.)


class TestMockBasics(unittest.TestCase):
    """Basic Mock object usage."""

    def test_mock_method(self):
        """Mock objects accept any method call."""
        mock = Mock()
        mock.some_method(1, 2, 3)
        # Verify the call happened:
        mock.some_method.assert_called_once_with(1, 2, 3)

    def test_mock_return_value(self):
        """Set what a mock returns."""
        mock = Mock()
        mock.get_price.return_value = 9.99
        self.assertEqual(mock.get_price(), 9.99)
        self.assertEqual(mock.get_price("any", "args"), 9.99)

    def test_mock_side_effect_exception(self):
        """Make a mock raise an exception."""
        mock = Mock()
        mock.connect.side_effect = ConnectionError("No network")
        with self.assertRaises(ConnectionError):
            mock.connect()

    def test_mock_side_effect_values(self):
        """Return different values on successive calls."""
        mock = Mock()
        mock.read.side_effect = ["line 1", "line 2", "line 3"]
        self.assertEqual(mock.read(), "line 1")
        self.assertEqual(mock.read(), "line 2")
        self.assertEqual(mock.read(), "line 3")

    def test_mock_side_effect_function(self):
        """Use a function to compute return value."""
        mock = Mock()
        mock.double.side_effect = lambda x: x * 2
        self.assertEqual(mock.double(5), 10)
        self.assertEqual(mock.double(3), 6)

    def test_mock_call_tracking(self):
        """Mock records all calls for inspection."""
        mock = Mock()
        mock(1)
        mock(2, key="value")
        mock(3)

        self.assertEqual(mock.call_count, 3)
        mock.assert_called_with(3)  # last call
        self.assertEqual(
            mock.call_args_list,
            [call(1), call(2, key="value"), call(3)]
        )

    def test_magic_mock(self):
        """MagicMock has magic methods pre-configured."""
        mock = MagicMock()
        mock.__len__.return_value = 5
        mock.__str__.return_value = "I'm a mock!"

        self.assertEqual(len(mock), 5)
        self.assertEqual(str(mock), "I'm a mock!")


# =============================================================
# SECTION 3 — MOCKING EXTERNAL DEPENDENCIES
# =============================================================
#
# The WeatherReporter depends on WeatherService.
# We mock the service to test the reporter in isolation.


class TestWeatherReporter(unittest.TestCase):
    """Test WeatherReporter by mocking WeatherService."""

    def setUp(self):
        # Create a mock service
        self.mock_service = Mock(spec=WeatherService)
        self.reporter = WeatherReporter(self.mock_service)

    def test_hot_weather_report(self):
        """Test report when temperature is above 30."""
        self.mock_service.get_temperature.return_value = 35
        report = self.reporter.daily_report("Istanbul")
        self.assertIn("Hot", report)
        self.assertIn("35", report)
        # Verify the service was called correctly:
        self.mock_service.get_temperature.assert_called_once_with(
            "Istanbul"
        )

    def test_pleasant_weather_report(self):
        self.mock_service.get_temperature.return_value = 25
        report = self.reporter.daily_report("London")
        self.assertIn("Pleasant", report)

    def test_cool_weather_report(self):
        self.mock_service.get_temperature.return_value = 15
        report = self.reporter.daily_report("Berlin")
        self.assertIn("jacket", report)

    def test_cold_weather_report(self):
        self.mock_service.get_temperature.return_value = 5
        report = self.reporter.daily_report("Moscow")
        self.assertIn("Cold", report)

    def test_picnic_weather(self):
        self.mock_service.get_temperature.return_value = 22
        self.assertTrue(self.reporter.is_good_for_picnic("Paris"))

    def test_not_picnic_weather(self):
        self.mock_service.get_temperature.return_value = 35
        self.assertFalse(self.reporter.is_good_for_picnic("Dubai"))


# =============================================================
# SECTION 4 — patch DECORATOR AND CONTEXT MANAGER
# =============================================================
#
# patch() temporarily replaces an object with a Mock.
# It restores the original after the test.
#
# CRITICAL RULE: Patch where it's LOOKED UP, not where defined!
#   If module_a imports func from module_b,
#   patch 'module_a.func', NOT 'module_b.func'


class TestUserManager(unittest.TestCase):
    """Test UserManager with a mocked database."""

    def setUp(self):
        self.mock_db = Mock()
        self.manager = UserManager(self.mock_db)

    def test_create_user(self):
        self.mock_db.insert.return_value = 42
        user_id = self.manager.create_user("Alice", "alice@test.com")
        self.assertEqual(user_id, 42)
        self.mock_db.insert.assert_called_once_with(
            "users",
            {"name": "Alice", "email": "alice@test.com"}
        )

    def test_create_user_empty_name(self):
        with self.assertRaises(ValueError):
            self.manager.create_user("", "test@test.com")
        # Database should NOT be called:
        self.mock_db.insert.assert_not_called()

    def test_create_user_invalid_email(self):
        with self.assertRaises(ValueError):
            self.manager.create_user("Alice", "not-an-email")

    def test_get_user(self):
        self.mock_db.find.return_value = {
            "name": "Alice", "email": "alice@test.com"
        }
        user = self.manager.get_user(42)
        self.assertEqual(user["name"], "Alice")

    def test_delete_existing_user(self):
        self.mock_db.find.return_value = {"name": "Alice"}
        result = self.manager.delete_user(42)
        self.assertTrue(result)
        self.mock_db.delete.assert_called_once_with("users", 42)

    def test_delete_nonexistent_user(self):
        self.mock_db.find.return_value = None
        with self.assertRaises(ValueError):
            self.manager.delete_user(999)


class TestPatchDecorator(unittest.TestCase):
    """Demonstrates @patch decorator."""

    @patch.dict(os.environ, {"API_KEY": "test-key-123"})
    def test_environment_variable(self):
        """patch.dict temporarily modifies a dictionary."""
        self.assertEqual(os.environ["API_KEY"], "test-key-123")

    @patch.dict(
        os.environ,
        {"DEBUG": "true", "PORT": "8080"},
        clear=False
    )
    def test_multiple_env_vars(self):
        self.assertEqual(os.environ["DEBUG"], "true")
        self.assertEqual(os.environ["PORT"], "8080")


class TestMockOpen(unittest.TestCase):
    """Test file operations with mock_open."""

    def test_read_config(self):
        """mock_open simulates file reading."""
        config_data = '{"debug": true, "port": 8080}'
        processor = FileProcessor()

        with patch("builtins.open", mock_open(read_data=config_data)):
            result = processor.read_config("fake_path.json")

        self.assertEqual(result["debug"], True)
        self.assertEqual(result["port"], 8080)

    def test_count_lines(self):
        """mock_open with multiple lines."""
        file_content = "line 1\nline 2\nline 3\n"
        processor = FileProcessor()

        with patch("builtins.open",
                   mock_open(read_data=file_content)):
            count = processor.count_lines("fake_file.txt")

        self.assertEqual(count, 3)


class TestMockInput(unittest.TestCase):
    """Mocking user input and print output."""

    @patch("builtins.input", return_value="Alice")
    def test_mock_input(self, mock_input):
        """Mock input() to avoid waiting for user."""
        name = input("Enter name: ")
        self.assertEqual(name, "Alice")
        mock_input.assert_called_once_with("Enter name: ")

    @patch("builtins.input", side_effect=["Alice", "25"])
    def test_mock_multiple_inputs(self, mock_input):
        """side_effect returns values in sequence."""
        name = input("Name: ")
        age = input("Age: ")
        self.assertEqual(name, "Alice")
        self.assertEqual(age, "25")


# =============================================================
# SECTION 5 — SUBTESTS
# =============================================================
#
# Without subtests, a test stops at the FIRST failure.
# With subtests, ALL cases are tested and reported.


class TestWithSubtests(unittest.TestCase):
    """Subtests: test many cases without stopping at first failure."""

    def test_is_palindrome(self):
        """Test multiple palindrome cases with subtests."""
        cases = [
            ("racecar", True),
            ("hello", False),
            ("madam", True),
            ("python", False),
            ("", True),
            ("a", True),
            ("ab", False),
            ("aba", True),
        ]
        for text, expected in cases:
            with self.subTest(text=text):
                result = text == text[::-1]
                self.assertEqual(
                    result, expected,
                    f"is_palindrome('{text}') should be {expected}"
                )

    def test_square_numbers(self):
        """Test squaring with subtests."""
        cases = {0: 0, 1: 1, 2: 4, 3: 9, -1: 1, -3: 9, 10: 100}
        for num, expected in cases.items():
            with self.subTest(num=num):
                self.assertEqual(num ** 2, expected)


# =============================================================
# SECTION 6 — TESTING PATTERNS
# =============================================================


class TestGenerators(unittest.TestCase):
    """Testing generator functions."""

    def test_generator_values(self):
        def count_up(n):
            for i in range(1, n + 1):
                yield i

        gen = count_up(3)
        self.assertEqual(next(gen), 1)
        self.assertEqual(next(gen), 2)
        self.assertEqual(next(gen), 3)
        with self.assertRaises(StopIteration):
            next(gen)

    def test_generator_as_list(self):
        def evens(n):
            for i in range(0, n, 2):
                yield i

        self.assertEqual(list(evens(10)), [0, 2, 4, 6, 8])


class TestDecorators(unittest.TestCase):
    """Testing decorator functions."""

    def test_decorator_preserves_behavior(self):
        def double_result(func):
            def wrapper(*args, **kwargs):
                return func(*args, **kwargs) * 2
            return wrapper

        @double_result
        def add(a, b):
            return a + b

        self.assertEqual(add(2, 3), 10)  # (2+3) * 2

    def test_decorator_tracks_calls(self):
        call_log = []

        def log_calls(func):
            def wrapper(*args, **kwargs):
                call_log.append(func.__name__)
                return func(*args, **kwargs)
            return wrapper

        @log_calls
        def greet(name):
            return f"Hello, {name}!"

        greet("Alice")
        greet("Bob")
        self.assertEqual(call_log, ["greet", "greet"])


class TestContextManagers(unittest.TestCase):
    """Testing context managers."""

    def test_tempdir_context_manager(self):
        """Test using a real context manager."""
        with tempfile.TemporaryDirectory() as tmpdir:
            filepath = os.path.join(tmpdir, "test.txt")
            with open(filepath, "w") as f:
                f.write("hello")
            with open(filepath, "r") as f:
                self.assertEqual(f.read(), "hello")
        # tmpdir is deleted after 'with' block


# =============================================================
#  EXERCISES
# =============================================================
"""
EXERCISE 1 — Mock a Database
Create a mock database and test a function that:
  - Looks up a user by email
  - Returns None if not found
  - Returns user dict if found
  Test both cases using Mock().

EXERCISE 2 — Mock an API
Test a function that calls an external API:
  def get_user_name(api, user_id):
      response = api.get(f"/users/{user_id}")
      return response["name"]
  Mock the API to return different responses.

EXERCISE 3 — Test with Subtests
Write a test that checks if these are valid emails:
  "user@example.com" -> True
  "no-at-sign" -> False
  "user@" -> False
  "@domain.com" -> False
  "user@domain" -> True
  Use subtests so all cases are checked.

EXERCISE 4 — Mock File Reading
Test a function that reads a CSV file and returns
the number of rows. Use mock_open.

EXERCISE 5 — Test with patch.dict
Test a function that reads configuration from os.environ:
  def get_config():
      return {
          "debug": os.environ.get("DEBUG", "false") == "true",
          "port": int(os.environ.get("PORT", "8080")),
      }
  Use patch.dict to test different configurations.
"""


# --- Exercise Solutions ---

class TestExercise1MockDB(unittest.TestCase):
    """Exercise 1: Mock a database."""

    def test_user_found(self):
        db = Mock()
        db.find_by_email.return_value = {
            "name": "Alice", "email": "alice@test.com"
        }
        user = db.find_by_email("alice@test.com")
        self.assertEqual(user["name"], "Alice")

    def test_user_not_found(self):
        db = Mock()
        db.find_by_email.return_value = None
        user = db.find_by_email("nobody@test.com")
        self.assertIsNone(user)


class TestExercise3Subtests(unittest.TestCase):
    """Exercise 3: Email validation with subtests."""

    def test_email_validation(self):
        def is_valid_email(email):
            parts = email.split("@")
            return (
                "@" in email
                and len(parts) == 2
                and bool(parts[0])
                and bool(parts[1])
            )

        cases = [
            ("user@example.com", True),
            ("no-at-sign", False),
            ("user@", False),
            ("@domain.com", False),
            ("user@domain", True),
        ]
        for email, expected in cases:
            with self.subTest(email=email):
                self.assertEqual(is_valid_email(email), expected)


class TestExercise5Config(unittest.TestCase):
    """Exercise 5: Test with patch.dict."""

    def _get_config(self):
        return {
            "debug": os.environ.get("DEBUG", "false") == "true",
            "port": int(os.environ.get("PORT", "8080")),
        }

    @patch.dict(os.environ, {"DEBUG": "true", "PORT": "3000"})
    def test_custom_config(self):
        config = self._get_config()
        self.assertTrue(config["debug"])
        self.assertEqual(config["port"], 3000)

    @patch.dict(os.environ, {}, clear=True)
    def test_default_config(self):
        config = self._get_config()
        self.assertFalse(config["debug"])
        self.assertEqual(config["port"], 8080)


if __name__ == "__main__":
    unittest.main(verbosity=2)
