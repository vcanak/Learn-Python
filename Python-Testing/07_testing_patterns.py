"""
07 - Testing Patterns and Real-World Scenarios
================================================

Welcome to the seventh lesson in our Python Testing series!

In previous lessons, you learned the fundamentals of testing. Now it's time
to see how testing works in REAL projects. Think of this like moving from
practicing scales on a piano to actually playing songs.

This lesson covers:
    1. Testing Different Code Structures
    2. Mocking Patterns Cookbook
    3. Testing Data-Driven Code
    4. Testing Error Handling
    5. Testing Common Scenarios
    6. Refactoring for Testability

Each section has detailed explanations, real-world analogies, and complete
working examples that you can run and experiment with.

Requirements: Python 3.8+ (for IsolatedAsyncioTestCase)
"""

# ============================================================
# IMPORTS — All imports at the top (flake8 compliant)
# ============================================================
import asyncio
import json
import os
import random
import unittest
import datetime as _dt_module
from datetime import datetime
from io import StringIO
from unittest.mock import (
    MagicMock,
    Mock,
    mock_open,
    patch,
)


# ============================================================
# SECTION 1: Testing Different Code Structures
# ============================================================
#
# Real-world code comes in many shapes and sizes. Each structure
# requires a slightly different testing approach. Think of it
# like cooking — you don't bake a cake the same way you grill
# a steak, even though both are "cooking."
#
# We'll cover:
#   - Pure functions (the easiest to test)
#   - Functions with side effects
#   - Classes
#   - Generators
#   - Decorators
#   - Context managers
#   - Async code
# ============================================================


# --- 1a. Pure Functions ---
# A pure function always returns the same output for the same input.
# No side effects. Like a math function: f(x) = x + 1
# These are the EASIEST to test.

def calculate_discount(price, discount_percent):
    """Calculate discounted price. Pure function — no side effects."""
    if price < 0:
        raise ValueError("Price cannot be negative")
    if not 0 <= discount_percent <= 100:
        raise ValueError("Discount must be between 0 and 100")
    return round(price * (1 - discount_percent / 100), 2)


def celsius_to_fahrenheit(celsius):
    """Convert Celsius to Fahrenheit."""
    return round(celsius * 9 / 5 + 32, 2)


def is_palindrome(text):
    """Check if a string is a palindrome (ignoring case and spaces)."""
    cleaned = text.lower().replace(" ", "")
    return cleaned == cleaned[::-1]


class TestPureFunctions(unittest.TestCase):
    """
    Pure functions are a joy to test. No setup, no mocking,
    just input -> output verification.
    """

    def test_discount_normal(self):
        self.assertEqual(calculate_discount(100, 20), 80.0)

    def test_discount_zero_percent(self):
        self.assertEqual(calculate_discount(50, 0), 50.0)

    def test_discount_full(self):
        self.assertEqual(calculate_discount(200, 100), 0.0)

    def test_discount_decimal_result(self):
        self.assertEqual(calculate_discount(99.99, 15), 84.99)

    def test_discount_negative_price_raises(self):
        with self.assertRaises(ValueError):
            calculate_discount(-10, 20)

    def test_discount_invalid_percent_raises(self):
        with self.assertRaises(ValueError):
            calculate_discount(100, 110)

    def test_celsius_to_fahrenheit_freezing(self):
        self.assertEqual(celsius_to_fahrenheit(0), 32)

    def test_celsius_to_fahrenheit_boiling(self):
        self.assertEqual(celsius_to_fahrenheit(100), 212)

    def test_celsius_to_fahrenheit_negative(self):
        self.assertEqual(celsius_to_fahrenheit(-40), -40)

    def test_palindrome_simple(self):
        self.assertTrue(is_palindrome("racecar"))

    def test_palindrome_with_spaces(self):
        self.assertTrue(is_palindrome("A man a plan a canal Panama"))

    def test_palindrome_not(self):
        self.assertFalse(is_palindrome("hello"))


# --- 1b. Functions with Side Effects ---
# Side effects are changes a function makes to the outside world:
# writing files, printing, modifying global state, etc.
# Like ordering food — the side effect is that your wallet gets lighter.

_log_messages = []


def log_message(message, level="INFO"):
    """Log a message with a timestamp. Has side effects!"""
    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    entry = f"[{timestamp}] [{level}] {message}"
    _log_messages.append(entry)
    return entry


def reset_logs():
    """Clear all log messages."""
    _log_messages.clear()


class TestSideEffects(unittest.TestCase):
    """
    When testing side effects, we need to:
    1. Set up a clean state before each test
    2. Verify both the return value AND the side effect
    3. Clean up after ourselves
    """

    def setUp(self):
        """Reset the log before each test — fresh start!"""
        reset_logs()

    def test_log_message_adds_to_list(self):
        log_message("Hello")
        self.assertEqual(len(_log_messages), 1)

    def test_log_message_contains_text(self):
        log_message("Test message")
        self.assertIn("Test message", _log_messages[0])

    def test_log_message_contains_level(self):
        log_message("Error occurred", level="ERROR")
        self.assertIn("[ERROR]", _log_messages[0])

    def test_log_message_default_level(self):
        log_message("Info message")
        self.assertIn("[INFO]", _log_messages[0])

    def test_multiple_logs(self):
        log_message("First")
        log_message("Second")
        log_message("Third")
        self.assertEqual(len(_log_messages), 3)

    def test_reset_clears_logs(self):
        log_message("Something")
        reset_logs()
        self.assertEqual(len(_log_messages), 0)


# --- 1c. Testing Classes ---
# Classes bundle data and behavior together.
# Think of testing a class like test-driving a car:
# you test starting it, driving, braking, etc.

class Stack:
    """A simple stack (LIFO) data structure."""

    def __init__(self, max_size=None):
        self._items = []
        self._max_size = max_size

    def push(self, item):
        """Add an item to the top of the stack."""
        if self._max_size and len(self._items) >= self._max_size:
            raise OverflowError("Stack is full")
        self._items.append(item)

    def pop(self):
        """Remove and return the top item."""
        if self.is_empty():
            raise IndexError("Stack is empty")
        return self._items.pop()

    def peek(self):
        """Look at the top item without removing it."""
        if self.is_empty():
            raise IndexError("Stack is empty")
        return self._items[-1]

    def is_empty(self):
        """Check if the stack is empty."""
        return len(self._items) == 0

    def size(self):
        """Return the number of items in the stack."""
        return len(self._items)

    def __repr__(self):
        return f"Stack({self._items})"


class TestStack(unittest.TestCase):
    """
    When testing a class, create a fresh instance in setUp().
    Test each method, including edge cases and error conditions.
    """

    def setUp(self):
        """Create a fresh stack for each test."""
        self.stack = Stack()

    def test_new_stack_is_empty(self):
        self.assertTrue(self.stack.is_empty())

    def test_push_makes_non_empty(self):
        self.stack.push(1)
        self.assertFalse(self.stack.is_empty())

    def test_push_and_pop(self):
        self.stack.push("hello")
        result = self.stack.pop()
        self.assertEqual(result, "hello")

    def test_lifo_order(self):
        """LIFO = Last In, First Out."""
        self.stack.push(1)
        self.stack.push(2)
        self.stack.push(3)
        self.assertEqual(self.stack.pop(), 3)
        self.assertEqual(self.stack.pop(), 2)
        self.assertEqual(self.stack.pop(), 1)

    def test_peek_does_not_remove(self):
        self.stack.push(42)
        self.stack.peek()
        self.assertEqual(self.stack.size(), 1)

    def test_peek_returns_top(self):
        self.stack.push(10)
        self.stack.push(20)
        self.assertEqual(self.stack.peek(), 20)

    def test_size(self):
        self.stack.push("a")
        self.stack.push("b")
        self.assertEqual(self.stack.size(), 2)

    def test_pop_empty_raises(self):
        with self.assertRaises(IndexError):
            self.stack.pop()

    def test_peek_empty_raises(self):
        with self.assertRaises(IndexError):
            self.stack.peek()

    def test_max_size_overflow(self):
        small_stack = Stack(max_size=2)
        small_stack.push(1)
        small_stack.push(2)
        with self.assertRaises(OverflowError):
            small_stack.push(3)


# --- 1d. Testing Generators ---
# Generators produce values one at a time, like a ticket dispenser.
# Test them by consuming values and checking what comes out.

def fibonacci(n):
    """Generate first n Fibonacci numbers."""
    a, b = 0, 1
    for _ in range(n):
        yield a
        a, b = b, a + b


def countdown(start):
    """Count down from start to 1."""
    while start > 0:
        yield start
        start -= 1


def even_numbers(limit):
    """Generate even numbers up to (not including) limit."""
    for i in range(0, limit, 2):
        yield i


class TestGenerators(unittest.TestCase):
    """
    To test generators, convert them to lists or iterate manually.
    """

    def test_fibonacci_first_five(self):
        result = list(fibonacci(5))
        self.assertEqual(result, [0, 1, 1, 2, 3])

    def test_fibonacci_zero(self):
        result = list(fibonacci(0))
        self.assertEqual(result, [])

    def test_fibonacci_one(self):
        result = list(fibonacci(1))
        self.assertEqual(result, [0])

    def test_countdown(self):
        result = list(countdown(5))
        self.assertEqual(result, [5, 4, 3, 2, 1])

    def test_countdown_one(self):
        result = list(countdown(1))
        self.assertEqual(result, [1])

    def test_even_numbers(self):
        result = list(even_numbers(10))
        self.assertEqual(result, [0, 2, 4, 6, 8])

    def test_even_numbers_odd_limit(self):
        result = list(even_numbers(7))
        self.assertEqual(result, [0, 2, 4, 6])

    def test_generator_is_lazy(self):
        """Generators don't compute everything at once."""
        gen = fibonacci(1000000)
        first = next(gen)
        self.assertEqual(first, 0)
        # We didn't compute all 1,000,000 numbers!


# --- 1e. Testing Decorators ---
# Decorators wrap functions to add behavior. Like gift wrapping —
# the gift (function) is the same, but it has extra presentation.

def retry(max_attempts=3):
    """Decorator that retries a function on failure."""
    def decorator(func):
        def wrapper(*args, **kwargs):
            last_exception = None
            for attempt in range(max_attempts):
                try:
                    return func(*args, **kwargs)
                except Exception as e:
                    last_exception = e
            raise last_exception
        return wrapper
    return decorator


def validate_positive(func):
    """Decorator that ensures all numeric args are positive."""
    def wrapper(*args, **kwargs):
        for arg in args:
            if isinstance(arg, (int, float)) and arg < 0:
                raise ValueError(
                    f"Negative value not allowed: {arg}"
                )
        return func(*args, **kwargs)
    return wrapper


@validate_positive
def square_root(x):
    """Calculate square root (only positive numbers)."""
    return x ** 0.5


class TestDecorators(unittest.TestCase):
    """Test that decorators modify behavior correctly."""

    def test_retry_succeeds_first_try(self):
        call_count = 0

        @retry(max_attempts=3)
        def always_works():
            nonlocal call_count
            call_count += 1
            return "success"

        result = always_works()
        self.assertEqual(result, "success")
        self.assertEqual(call_count, 1)

    def test_retry_succeeds_after_failures(self):
        call_count = 0

        @retry(max_attempts=3)
        def fails_twice():
            nonlocal call_count
            call_count += 1
            if call_count < 3:
                raise ConnectionError("Not yet")
            return "finally!"

        result = fails_twice()
        self.assertEqual(result, "finally!")
        self.assertEqual(call_count, 3)

    def test_retry_exhausted(self):
        @retry(max_attempts=2)
        def always_fails():
            raise RuntimeError("Nope")

        with self.assertRaises(RuntimeError):
            always_fails()

    def test_validate_positive_allows_positive(self):
        result = square_root(25)
        self.assertEqual(result, 5.0)

    def test_validate_positive_rejects_negative(self):
        with self.assertRaises(ValueError):
            square_root(-4)

    def test_validate_positive_allows_zero(self):
        result = square_root(0)
        self.assertEqual(result, 0.0)


# --- 1f. Testing Context Managers ---
# Context managers handle setup and teardown (the "with" statement).
# Like checking into a hotel: you get a room (enter),
# and it's cleaned when you leave (exit).

class DatabaseConnection:
    """Simulated database connection as a context manager."""

    def __init__(self, db_name):
        self.db_name = db_name
        self.connected = False
        self.queries = []

    def __enter__(self):
        self.connected = True
        return self

    def __exit__(self, exc_type, exc_val, exc_tb):
        self.connected = False
        return False  # Don't suppress exceptions

    def execute(self, query):
        if not self.connected:
            raise RuntimeError("Not connected to database")
        self.queries.append(query)
        return f"Executed: {query}"


class TestContextManager(unittest.TestCase):
    """Test both the context manager protocol and the wrapped resource."""

    def test_connected_inside_with(self):
        with DatabaseConnection("test.db") as db:
            self.assertTrue(db.connected)

    def test_disconnected_after_with(self):
        db = DatabaseConnection("test.db")
        with db:
            pass
        self.assertFalse(db.connected)

    def test_execute_inside_with(self):
        with DatabaseConnection("test.db") as db:
            result = db.execute("SELECT 1")
            self.assertEqual(result, "Executed: SELECT 1")

    def test_execute_outside_with_raises(self):
        db = DatabaseConnection("test.db")
        with self.assertRaises(RuntimeError):
            db.execute("SELECT 1")

    def test_queries_are_recorded(self):
        with DatabaseConnection("test.db") as db:
            db.execute("CREATE TABLE users")
            db.execute("INSERT INTO users VALUES (1)")
            self.assertEqual(len(db.queries), 2)

    def test_disconnected_even_on_error(self):
        db = DatabaseConnection("test.db")
        try:
            with db:
                raise ValueError("Something went wrong")
        except ValueError:
            pass
        self.assertFalse(db.connected)


# --- 1g. Testing Async Code ---
# Async code uses 'async' and 'await' for non-blocking operations.
# Think of it like ordering at a restaurant — you don't stand at the
# kitchen waiting; you sit down and the waiter brings your food.

async def fetch_data(url):
    """Simulate fetching data from a URL."""
    await asyncio.sleep(0)  # Simulate network delay
    if "error" in url:
        raise ConnectionError(f"Failed to fetch {url}")
    return {"url": url, "status": 200, "data": "OK"}


async def fetch_multiple(urls):
    """Fetch data from multiple URLs concurrently."""
    results = []
    for url in urls:
        try:
            result = await fetch_data(url)
            results.append(result)
        except ConnectionError:
            results.append({"url": url, "status": 500, "data": None})
    return results


class TestAsyncCode(unittest.IsolatedAsyncioTestCase):
    """
    IsolatedAsyncioTestCase (Python 3.8+) lets you write async test
    methods. Just prefix your test methods with 'async def'.
    """

    async def test_fetch_data_success(self):
        result = await fetch_data("https://api.example.com/data")
        self.assertEqual(result["status"], 200)

    async def test_fetch_data_error(self):
        with self.assertRaises(ConnectionError):
            await fetch_data("https://api.example.com/error")

    async def test_fetch_multiple_all_success(self):
        urls = ["https://example.com/a", "https://example.com/b"]
        results = await fetch_multiple(urls)
        self.assertEqual(len(results), 2)
        self.assertTrue(all(r["status"] == 200 for r in results))

    async def test_fetch_multiple_with_error(self):
        urls = ["https://example.com/ok", "https://example.com/error"]
        results = await fetch_multiple(urls)
        self.assertEqual(results[0]["status"], 200)
        self.assertEqual(results[1]["status"], 500)


# ============================================================
# SECTION 2: Mocking Patterns Cookbook
# ============================================================
#
# Mocking is like using a stunt double in a movie. The real actor
# (dependency) is replaced with a stand-in (mock) that behaves
# exactly how you need for the scene (test).
#
# This section is a cookbook — each recipe solves a specific
# mocking problem you'll encounter in real projects.
# ============================================================


# --- 2a. Mock a Function in Another Module ---
# When your code calls a function from another module,
# you mock it where it's USED, not where it's defined.

def get_weather(city):
    """Imagine this calls a real weather API."""
    raise NotImplementedError("Real API call — should be mocked")


def weather_report(city):
    """Generate a weather report for a city."""
    data = get_weather(city)
    temp = data["temperature"]
    desc = data["description"]
    return f"Weather in {city}: {temp}C, {desc}"


class TestMockFunctionInModule(unittest.TestCase):
    """
    We mock get_weather so we don't make real API calls.
    The key is patching WHERE the function is looked up.
    """

    @patch(f"{__name__}.get_weather")
    def test_weather_report(self, mock_get_weather):
        mock_get_weather.return_value = {
            "temperature": 25,
            "description": "Sunny"
        }
        result = weather_report("Istanbul")
        self.assertEqual(result, "Weather in Istanbul: 25C, Sunny")
        mock_get_weather.assert_called_once_with("Istanbul")

    @patch(f"{__name__}.get_weather")
    def test_weather_report_cold(self, mock_get_weather):
        mock_get_weather.return_value = {
            "temperature": -5,
            "description": "Snowing"
        }
        result = weather_report("Moscow")
        self.assertIn("-5C", result)
        self.assertIn("Snowing", result)


# --- 2b. Mock datetime.now ---
# datetime.now() changes every millisecond, making it hard to test.
# We freeze time by mocking it.

def generate_log_entry(message):
    """Create a log entry with the current timestamp."""
    now = datetime.now()
    return f"[{now.strftime('%Y-%m-%d %H:%M:%S')}] {message}"


def is_business_hours():
    """Check if current time is within business hours (9-17)."""
    current_hour = datetime.now().hour
    return 9 <= current_hour < 17


class TestMockDatetime(unittest.TestCase):
    """
    Freeze time so tests are deterministic.
    Analogy: Stopping the clock during an exam.
    """

    @patch(f"{__name__}.datetime")
    def test_log_entry_format(self, mock_datetime):
        mock_datetime.now.return_value = _dt_module.datetime(
            2025, 6, 15, 10, 30, 0
        )
        result = generate_log_entry("Test")
        self.assertEqual(result, "[2025-06-15 10:30:00] Test")

    @patch(f"{__name__}.datetime")
    def test_business_hours_during(self, mock_datetime):
        fake_time = _dt_module.datetime(2025, 1, 1, 12, 0, 0)
        mock_datetime.now.return_value = fake_time
        self.assertTrue(is_business_hours())

    @patch(f"{__name__}.datetime")
    def test_business_hours_before(self, mock_datetime):
        fake_time = _dt_module.datetime(2025, 1, 1, 7, 0, 0)
        mock_datetime.now.return_value = fake_time
        self.assertFalse(is_business_hours())

    @patch(f"{__name__}.datetime")
    def test_business_hours_after(self, mock_datetime):
        fake_time = _dt_module.datetime(2025, 1, 1, 18, 0, 0)
        mock_datetime.now.return_value = fake_time
        self.assertFalse(is_business_hours())


# --- 2c. Mock open() for File Operations ---
# Reading/writing files in tests is fragile. mock_open() gives you
# a fake file that behaves like a real one.

def read_config(filepath):
    """Read a configuration file and return as dict."""
    with open(filepath, 'r') as f:
        return json.loads(f.read())


def write_config(filepath, config):
    """Write a configuration dict to a file."""
    with open(filepath, 'w') as f:
        f.write(json.dumps(config, indent=2))


def count_lines(filepath):
    """Count the number of lines in a file."""
    with open(filepath, 'r') as f:
        return len(f.readlines())


class TestMockOpen(unittest.TestCase):
    """
    mock_open() creates a fake file object.
    Like a movie prop book — looks real but isn't.
    """

    def test_read_config(self):
        fake_content = '{"debug": true, "port": 8080}'
        m = mock_open(read_data=fake_content)
        with patch("builtins.open", m):
            config = read_config("config.json")
        self.assertEqual(config["debug"], True)
        self.assertEqual(config["port"], 8080)

    def test_write_config(self):
        m = mock_open()
        with patch("builtins.open", m):
            write_config("config.json", {"key": "value"})
        m.assert_called_once_with("config.json", 'w')
        handle = m()
        handle.write.assert_called_once()

    def test_count_lines(self):
        fake_content = "line1\nline2\nline3\n"
        m = mock_open(read_data=fake_content)
        with patch("builtins.open", m):
            result = count_lines("test.txt")
        self.assertEqual(result, 3)


# --- 2d. Mock Environment Variables ---
# Environment variables configure your app. In tests, you want
# to control them without changing your actual environment.

def get_database_url():
    """Get database URL from environment."""
    url = os.environ.get("DATABASE_URL")
    if not url:
        return "sqlite:///default.db"
    return url


def get_app_mode():
    """Determine app mode from environment."""
    mode = os.environ.get("APP_MODE", "development")
    if mode not in ("development", "testing", "production"):
        raise ValueError(f"Unknown mode: {mode}")
    return mode


def get_feature_flags():
    """Read feature flags from environment variables."""
    flags = {}
    flags["dark_mode"] = os.environ.get(
        "FEATURE_DARK_MODE", "false"
    ).lower() == "true"
    flags["new_ui"] = os.environ.get(
        "FEATURE_NEW_UI", "false"
    ).lower() == "true"
    return flags


class TestMockEnvironment(unittest.TestCase):
    """
    patch.dict(os.environ, ...) temporarily sets environment variables.
    Like changing the weather in a flight simulator.
    """

    @patch.dict(os.environ, {"DATABASE_URL": "postgres://prod:5432/db"})
    def test_database_url_from_env(self):
        result = get_database_url()
        self.assertEqual(result, "postgres://prod:5432/db")

    @patch.dict(os.environ, {}, clear=True)
    def test_database_url_default(self):
        result = get_database_url()
        self.assertEqual(result, "sqlite:///default.db")

    @patch.dict(os.environ, {"APP_MODE": "production"})
    def test_app_mode_production(self):
        self.assertEqual(get_app_mode(), "production")

    @patch.dict(os.environ, {"APP_MODE": "invalid"})
    def test_app_mode_invalid_raises(self):
        with self.assertRaises(ValueError):
            get_app_mode()

    @patch.dict(os.environ, {
        "FEATURE_DARK_MODE": "true",
        "FEATURE_NEW_UI": "false"
    })
    def test_feature_flags(self):
        flags = get_feature_flags()
        self.assertTrue(flags["dark_mode"])
        self.assertFalse(flags["new_ui"])


# --- 2e. Mock input(), print(), and random ---
# Interactive functions are tricky because they wait for human
# input. We mock them to simulate the human.

def greet_user():
    """Ask for user's name and greet them."""
    name = input("What is your name? ")
    greeting = f"Hello, {name}! Welcome!"
    print(greeting)
    return greeting


def number_guessing_game(secret):
    """Simple number guessing — returns number of attempts."""
    attempts = 0
    while True:
        attempts += 1
        guess = int(input("Guess a number: "))
        if guess == secret:
            print(f"Correct! It took {attempts} attempts.")
            return attempts
        elif guess < secret:
            print("Too low!")
        else:
            print("Too high!")


def roll_dice(num_dice=2):
    """Roll some dice and return the results."""
    rolls = [random.randint(1, 6) for _ in range(num_dice)]
    total = sum(rolls)
    return {"rolls": rolls, "total": total}


class TestMockInputPrintRandom(unittest.TestCase):
    """
    Mock input() to feed fake user input.
    Mock print() to capture output.
    Mock random to make "random" deterministic.
    """

    @patch("builtins.input", return_value="Alice")
    @patch("builtins.print")
    def test_greet_user(self, mock_print, mock_input):
        result = greet_user()
        self.assertEqual(result, "Hello, Alice! Welcome!")
        mock_input.assert_called_once_with("What is your name? ")
        mock_print.assert_called_once_with("Hello, Alice! Welcome!")

    @patch("builtins.input", side_effect=["50", "75", "63", "70"])
    @patch("builtins.print")
    def test_guessing_game(self, mock_print, mock_input):
        attempts = number_guessing_game(70)
        self.assertEqual(attempts, 4)

    @patch(f"{__name__}.random")
    def test_roll_dice(self, mock_random):
        mock_random.randint.side_effect = [3, 5]
        result = roll_dice(2)
        self.assertEqual(result["rolls"], [3, 5])
        self.assertEqual(result["total"], 8)

    @patch(f"{__name__}.random")
    def test_roll_single_die(self, mock_random):
        mock_random.randint.return_value = 6
        result = roll_dice(1)
        self.assertEqual(result["rolls"], [6])
        self.assertEqual(result["total"], 6)


# --- 2f. Chaining Mocks ---
# Sometimes you need to mock a chain of calls like:
#   response = requests.get(url).json()
# This requires configuring nested mock return values.

class APIClient:
    """Client that makes HTTP-like requests."""

    def __init__(self, base_url):
        self.base_url = base_url
        self.session = None

    def connect(self):
        """Establish a session (would be real HTTP in production)."""
        self.session = MagicMock()
        return self

    def get_user(self, user_id):
        """Get user data through the session."""
        response = self.session.get(
            f"{self.base_url}/users/{user_id}"
        )
        data = response.json()
        return data


class TestChainingMocks(unittest.TestCase):
    """
    Chaining mocks is like building a chain of dominoes —
    each mock's return value triggers the next.
    """

    def test_get_user_through_session(self):
        client = APIClient("https://api.example.com")
        client.connect()

        # Configure the mock chain:
        # session.get(url) -> response -> response.json() -> data
        mock_response = MagicMock()
        mock_response.json.return_value = {
            "id": 1,
            "name": "Alice"
        }
        client.session.get.return_value = mock_response

        result = client.get_user(1)
        self.assertEqual(result["name"], "Alice")
        client.session.get.assert_called_once_with(
            "https://api.example.com/users/1"
        )

    def test_get_user_different_users(self):
        client = APIClient("https://api.example.com")
        client.connect()

        mock_response = MagicMock()
        mock_response.json.side_effect = [
            {"id": 1, "name": "Alice"},
            {"id": 2, "name": "Bob"},
        ]
        client.session.get.return_value = mock_response

        user1 = client.get_user(1)
        user2 = client.get_user(2)
        self.assertEqual(user1["name"], "Alice")
        self.assertEqual(user2["name"], "Bob")


# ============================================================
# SECTION 3: Testing Data-Driven Code
# ============================================================
#
# Data-driven testing uses test data to drive test cases.
# Instead of writing 10 similar tests, you define 10 data sets
# and one test that loops through them.
#
# Analogy: A restaurant taste-tester doesn't write a new process
# for each dish — they have ONE process and test MANY dishes.
# ============================================================


# --- 3a. Using Test Data ---

def classify_age(age):
    """Classify a person by age group."""
    if age < 0:
        raise ValueError("Age cannot be negative")
    if age < 2:
        return "infant"
    if age < 13:
        return "child"
    if age < 18:
        return "teenager"
    if age < 65:
        return "adult"
    return "senior"


def parse_email(email):
    """Extract username and domain from an email address."""
    if "@" not in email:
        raise ValueError(f"Invalid email: {email}")
    parts = email.split("@")
    if len(parts) != 2 or not parts[0] or not parts[1]:
        raise ValueError(f"Invalid email: {email}")
    return {"username": parts[0], "domain": parts[1]}


class TestDataDriven(unittest.TestCase):
    """
    Use subTest() to run multiple data sets in one test method.
    Each data set runs independently — if one fails, others still run.
    """

    def test_classify_age_normal_cases(self):
        """Test with a table of inputs and expected outputs."""
        test_data = [
            (0, "infant"),
            (1, "infant"),
            (2, "child"),
            (7, "child"),
            (12, "child"),
            (13, "teenager"),
            (17, "teenager"),
            (18, "adult"),
            (30, "adult"),
            (64, "adult"),
            (65, "senior"),
            (100, "senior"),
        ]
        for age, expected in test_data:
            with self.subTest(age=age):
                self.assertEqual(classify_age(age), expected)

    def test_parse_email_valid(self):
        test_data = [
            ("user@example.com", "user", "example.com"),
            ("a@b.co", "a", "b.co"),
            ("first.last@company.org", "first.last", "company.org"),
        ]
        for email, exp_user, exp_domain in test_data:
            with self.subTest(email=email):
                result = parse_email(email)
                self.assertEqual(result["username"], exp_user)
                self.assertEqual(result["domain"], exp_domain)

    def test_parse_email_invalid(self):
        invalid_emails = [
            "no_at_sign",
            "@no_username",
            "no_domain@",
            "two@@ats",
        ]
        for email in invalid_emails:
            with self.subTest(email=email):
                with self.assertRaises(ValueError):
                    parse_email(email)


# --- 3b. Boundary Value Testing ---
# Bugs love to hide at boundaries! Like fences — the posts (boundaries)
# are where things can go wrong, not the panels between them.

def grade_score(score):
    """Convert a numeric score (0-100) to a letter grade."""
    if not isinstance(score, (int, float)):
        raise TypeError("Score must be a number")
    if score < 0 or score > 100:
        raise ValueError("Score must be between 0 and 100")
    if score >= 90:
        return "A"
    if score >= 80:
        return "B"
    if score >= 70:
        return "C"
    if score >= 60:
        return "D"
    return "F"


class TestBoundaryValues(unittest.TestCase):
    """
    Test the exact boundary values and one step on each side.
    """

    def test_grade_boundaries(self):
        """Test at the exact boundaries where grades change."""
        boundary_tests = [
            (0, "F"),
            (59, "F"),
            (60, "D"),
            (69, "D"),
            (70, "C"),
            (79, "C"),
            (80, "B"),
            (89, "B"),
            (90, "A"),
            (100, "A"),
        ]
        for score, expected in boundary_tests:
            with self.subTest(score=score):
                self.assertEqual(grade_score(score), expected)

    def test_grade_out_of_range(self):
        """Test values just outside the valid range."""
        with self.assertRaises(ValueError):
            grade_score(-1)
        with self.assertRaises(ValueError):
            grade_score(101)

    def test_grade_type_error(self):
        with self.assertRaises(TypeError):
            grade_score("A")


# --- 3c. Equivalence Partitioning ---
# Instead of testing every possible input, divide inputs into groups
# (partitions) where all values in a group should behave the same.

def shipping_cost(weight_kg, destination):
    """
    Calculate shipping cost based on weight and destination.
    Domestic: up to 1kg = 5, up to 5kg = 10, over 5kg = 20
    International: up to 1kg = 15, up to 5kg = 30, over 5kg = 50
    """
    if weight_kg <= 0:
        raise ValueError("Weight must be positive")
    if destination not in ("domestic", "international"):
        raise ValueError(f"Unknown destination: {destination}")

    if destination == "domestic":
        if weight_kg <= 1:
            return 5
        elif weight_kg <= 5:
            return 10
        else:
            return 20
    else:
        if weight_kg <= 1:
            return 15
        elif weight_kg <= 5:
            return 30
        else:
            return 50


class TestEquivalencePartitioning(unittest.TestCase):
    """
    We test ONE representative value from each partition,
    plus the boundary values.
    """

    def test_domestic_light(self):
        self.assertEqual(shipping_cost(0.5, "domestic"), 5)

    def test_domestic_medium(self):
        self.assertEqual(shipping_cost(3, "domestic"), 10)

    def test_domestic_heavy(self):
        self.assertEqual(shipping_cost(10, "domestic"), 20)

    def test_international_light(self):
        self.assertEqual(shipping_cost(0.5, "international"), 15)

    def test_international_medium(self):
        self.assertEqual(shipping_cost(3, "international"), 30)

    def test_international_heavy(self):
        self.assertEqual(shipping_cost(10, "international"), 50)

    def test_boundary_one_kg_domestic(self):
        self.assertEqual(shipping_cost(1, "domestic"), 5)
        self.assertEqual(shipping_cost(1.01, "domestic"), 10)

    def test_boundary_five_kg_domestic(self):
        self.assertEqual(shipping_cost(5, "domestic"), 10)
        self.assertEqual(shipping_cost(5.01, "domestic"), 20)

    def test_invalid_weight(self):
        with self.assertRaises(ValueError):
            shipping_cost(0, "domestic")

    def test_invalid_destination(self):
        with self.assertRaises(ValueError):
            shipping_cost(1, "mars")


# ============================================================
# SECTION 4: Testing Error Handling
# ============================================================
#
# Good error handling is like a safety net for tightrope walkers.
# Testing error handling ensures that safety net actually works!
#
# We need to test:
#   - The RIGHT exception is raised
#   - The error MESSAGE is helpful
#   - The code RECOVERS gracefully
#   - Retry logic works
# ============================================================


# --- 4a. Testing the Right Exception ---

class BankAccount:
    """A bank account with balance validation."""

    def __init__(self, owner, balance=0):
        self.owner = owner
        self.balance = balance

    def deposit(self, amount):
        if amount <= 0:
            raise ValueError("Deposit amount must be positive")
        self.balance += amount
        return self.balance

    def withdraw(self, amount):
        if amount <= 0:
            raise ValueError("Withdrawal amount must be positive")
        if amount > self.balance:
            raise InsufficientFundsError(
                f"Cannot withdraw {amount}: "
                f"only {self.balance} available"
            )
        self.balance -= amount
        return self.balance


class InsufficientFundsError(Exception):
    """Custom exception for insufficient funds."""
    pass


class TestExceptionTypes(unittest.TestCase):
    """Verify that the correct exception type is raised."""

    def setUp(self):
        self.account = BankAccount("Alice", balance=100)

    def test_deposit_negative_raises_value_error(self):
        with self.assertRaises(ValueError):
            self.account.deposit(-50)

    def test_withdraw_too_much_raises_custom_error(self):
        with self.assertRaises(InsufficientFundsError):
            self.account.withdraw(200)

    def test_withdraw_negative_raises_value_error(self):
        """Negative withdrawal is ValueError, NOT InsufficientFundsError."""
        with self.assertRaises(ValueError):
            self.account.withdraw(-10)

    def test_deposit_zero_raises(self):
        with self.assertRaises(ValueError):
            self.account.deposit(0)


# --- 4b. Testing Error Messages ---

class TestErrorMessages(unittest.TestCase):
    """
    Error messages should be helpful and specific.
    A good error message tells the user WHAT went wrong and
    gives enough context to fix it.
    """

    def setUp(self):
        self.account = BankAccount("Alice", balance=50)

    def test_insufficient_funds_message(self):
        with self.assertRaises(InsufficientFundsError) as ctx:
            self.account.withdraw(100)
        message = str(ctx.exception)
        self.assertIn("100", message)
        self.assertIn("50", message)

    def test_deposit_error_message(self):
        with self.assertRaises(ValueError) as ctx:
            self.account.deposit(-10)
        self.assertIn("positive", str(ctx.exception).lower())


# --- 4c. Testing Graceful Error Handling ---

def safe_divide(a, b):
    """Divide a by b, returning None on error."""
    try:
        return a / b
    except ZeroDivisionError:
        return None
    except TypeError:
        return None


def safe_json_parse(text):
    """Parse JSON, returning a default dict on error."""
    try:
        return json.loads(text)
    except (json.JSONDecodeError, TypeError):
        return {}


class TestGracefulHandling(unittest.TestCase):
    """
    Sometimes functions should NOT raise exceptions.
    Instead, they return a safe default value.
    """

    def test_safe_divide_normal(self):
        self.assertEqual(safe_divide(10, 2), 5)

    def test_safe_divide_by_zero(self):
        self.assertIsNone(safe_divide(10, 0))

    def test_safe_divide_type_error(self):
        self.assertIsNone(safe_divide("a", 2))

    def test_safe_json_parse_valid(self):
        result = safe_json_parse('{"key": "value"}')
        self.assertEqual(result, {"key": "value"})

    def test_safe_json_parse_invalid(self):
        result = safe_json_parse("not json at all")
        self.assertEqual(result, {})

    def test_safe_json_parse_none(self):
        result = safe_json_parse(None)
        self.assertEqual(result, {})


# --- 4d. Testing Retry Logic ---

class RetryableOperation:
    """An operation that can be retried on failure."""

    def __init__(self, max_retries=3):
        self.max_retries = max_retries
        self.attempts = 0
        self.last_error = None

    def execute(self, operation):
        """
        Try to execute the operation, retrying on failure.
        Returns (success: bool, result_or_error).
        """
        self.attempts = 0
        self.last_error = None

        for attempt in range(self.max_retries):
            self.attempts = attempt + 1
            try:
                result = operation()
                return True, result
            except Exception as e:
                self.last_error = e

        return False, self.last_error


class TestRetryLogic(unittest.TestCase):
    """Test that retry logic correctly retries and eventually gives up."""

    def test_success_on_first_try(self):
        op = RetryableOperation(max_retries=3)
        success, result = op.execute(lambda: "done")
        self.assertTrue(success)
        self.assertEqual(result, "done")
        self.assertEqual(op.attempts, 1)

    def test_success_after_retries(self):
        call_count = 0

        def flaky():
            nonlocal call_count
            call_count += 1
            if call_count < 3:
                raise ConnectionError("Network error")
            return "success"

        op = RetryableOperation(max_retries=3)
        success, result = op.execute(flaky)
        self.assertTrue(success)
        self.assertEqual(result, "success")
        self.assertEqual(op.attempts, 3)

    def test_failure_after_all_retries(self):
        op = RetryableOperation(max_retries=2)

        def always_fail():
            raise TimeoutError("Timed out")

        success, error = op.execute(always_fail)
        self.assertFalse(success)
        self.assertIsInstance(error, TimeoutError)
        self.assertEqual(op.attempts, 2)


# ============================================================
# SECTION 5: Testing Common Scenarios
# ============================================================
#
# Let's put it all together with common real-world scenarios.
# These are mini-projects that demonstrate testing patterns
# you'll use every day.
# ============================================================


# --- 5a. Calculator with History ---

class Calculator:
    """A calculator that keeps a history of operations."""

    def __init__(self):
        self.history = []

    def add(self, a, b):
        result = a + b
        self._record("add", a, b, result)
        return result

    def subtract(self, a, b):
        result = a - b
        self._record("subtract", a, b, result)
        return result

    def multiply(self, a, b):
        result = a * b
        self._record("multiply", a, b, result)
        return result

    def divide(self, a, b):
        if b == 0:
            raise ZeroDivisionError("Cannot divide by zero")
        result = a / b
        self._record("divide", a, b, result)
        return result

    def _record(self, op, a, b, result):
        self.history.append({
            "operation": op, "a": a, "b": b, "result": result
        })

    def clear_history(self):
        self.history.clear()

    def last_result(self):
        if not self.history:
            return None
        return self.history[-1]["result"]


class TestCalculator(unittest.TestCase):

    def setUp(self):
        self.calc = Calculator()

    def test_add(self):
        self.assertEqual(self.calc.add(2, 3), 5)

    def test_subtract(self):
        self.assertEqual(self.calc.subtract(10, 4), 6)

    def test_multiply(self):
        self.assertEqual(self.calc.multiply(3, 7), 21)

    def test_divide(self):
        self.assertEqual(self.calc.divide(10, 2), 5)

    def test_divide_by_zero(self):
        with self.assertRaises(ZeroDivisionError):
            self.calc.divide(10, 0)

    def test_history_records_operations(self):
        self.calc.add(1, 2)
        self.calc.multiply(3, 4)
        self.assertEqual(len(self.calc.history), 2)
        self.assertEqual(self.calc.history[0]["operation"], "add")

    def test_last_result(self):
        self.calc.add(5, 5)
        self.calc.subtract(10, 3)
        self.assertEqual(self.calc.last_result(), 7)

    def test_last_result_empty(self):
        self.assertIsNone(self.calc.last_result())

    def test_clear_history(self):
        self.calc.add(1, 1)
        self.calc.clear_history()
        self.assertEqual(len(self.calc.history), 0)


# --- 5b. User Validation ---

def validate_username(username):
    """Validate a username according to rules."""
    errors = []
    if len(username) < 3:
        errors.append("Username must be at least 3 characters")
    if len(username) > 20:
        errors.append("Username must be at most 20 characters")
    if not username[0].isalpha():
        errors.append("Username must start with a letter")
    if not all(c.isalnum() or c == '_' for c in username):
        errors.append(
            "Username can only contain letters, numbers, _"
        )
    return errors


def validate_password(password):
    """Validate a password according to security rules."""
    errors = []
    if len(password) < 8:
        errors.append("Password must be at least 8 characters")
    if not any(c.isupper() for c in password):
        errors.append("Password must contain an uppercase letter")
    if not any(c.islower() for c in password):
        errors.append("Password must contain a lowercase letter")
    if not any(c.isdigit() for c in password):
        errors.append("Password must contain a digit")
    return errors


class TestUserValidation(unittest.TestCase):

    def test_valid_username(self):
        self.assertEqual(validate_username("alice_123"), [])

    def test_username_too_short(self):
        errors = validate_username("ab")
        self.assertTrue(any("3 characters" in e for e in errors))

    def test_username_too_long(self):
        errors = validate_username("a" * 21)
        self.assertTrue(any("20 characters" in e for e in errors))

    def test_username_starts_with_number(self):
        errors = validate_username("1user")
        self.assertTrue(
            any("start with a letter" in e for e in errors)
        )

    def test_username_special_chars(self):
        errors = validate_username("user@name")
        self.assertTrue(
            any("letters, numbers" in e for e in errors)
        )

    def test_valid_password(self):
        self.assertEqual(validate_password("Secure1pass"), [])

    def test_password_too_short(self):
        errors = validate_password("Ab1")
        self.assertTrue(any("8 characters" in e for e in errors))

    def test_password_no_uppercase(self):
        errors = validate_password("lowercase1")
        self.assertTrue(any("uppercase" in e for e in errors))

    def test_password_no_digit(self):
        errors = validate_password("NoDigitsHere")
        self.assertTrue(any("digit" in e for e in errors))


# --- 5c. Shopping Cart ---

class ShoppingCart:
    """A shopping cart with items and pricing."""

    def __init__(self):
        self.items = {}

    def add_item(self, name, price, quantity=1):
        if price < 0:
            raise ValueError("Price cannot be negative")
        if quantity <= 0:
            raise ValueError("Quantity must be positive")
        if name in self.items:
            self.items[name]["quantity"] += quantity
        else:
            self.items[name] = {
                "price": price, "quantity": quantity
            }

    def remove_item(self, name):
        if name not in self.items:
            raise KeyError(f"Item '{name}' not in cart")
        del self.items[name]

    def get_total(self):
        return sum(
            item["price"] * item["quantity"]
            for item in self.items.values()
        )

    def apply_discount(self, percent):
        if not 0 <= percent <= 100:
            raise ValueError(
                "Discount must be between 0 and 100"
            )
        total = self.get_total()
        return round(total * (1 - percent / 100), 2)

    def item_count(self):
        return sum(
            item["quantity"] for item in self.items.values()
        )

    def is_empty(self):
        return len(self.items) == 0


class TestShoppingCart(unittest.TestCase):

    def setUp(self):
        self.cart = ShoppingCart()

    def test_new_cart_is_empty(self):
        self.assertTrue(self.cart.is_empty())

    def test_add_item(self):
        self.cart.add_item("Apple", 1.50)
        self.assertFalse(self.cart.is_empty())

    def test_add_item_quantity(self):
        self.cart.add_item("Banana", 0.75, quantity=3)
        self.assertEqual(self.cart.item_count(), 3)

    def test_add_same_item_increases_quantity(self):
        self.cart.add_item("Apple", 1.50, quantity=2)
        self.cart.add_item("Apple", 1.50, quantity=3)
        self.assertEqual(
            self.cart.items["Apple"]["quantity"], 5
        )

    def test_get_total(self):
        self.cart.add_item("Book", 10.00, quantity=2)
        self.cart.add_item("Pen", 1.50, quantity=3)
        expected = 10.00 * 2 + 1.50 * 3
        self.assertEqual(self.cart.get_total(), expected)

    def test_remove_item(self):
        self.cart.add_item("Item", 5.00)
        self.cart.remove_item("Item")
        self.assertTrue(self.cart.is_empty())

    def test_remove_nonexistent_raises(self):
        with self.assertRaises(KeyError):
            self.cart.remove_item("Ghost")

    def test_apply_discount(self):
        self.cart.add_item("Laptop", 1000)
        discounted = self.cart.apply_discount(10)
        self.assertEqual(discounted, 900.0)

    def test_negative_price_raises(self):
        with self.assertRaises(ValueError):
            self.cart.add_item("Bad", -5)

    def test_zero_quantity_raises(self):
        with self.assertRaises(ValueError):
            self.cart.add_item("Bad", 5, quantity=0)


# --- 5d. API Client (Mocked) ---

class WeatherService:
    """A weather service that depends on an external API."""

    def __init__(self, api_client):
        self.api_client = api_client

    def get_forecast(self, city):
        """Get weather forecast for a city."""
        response = self.api_client.get(f"/weather/{city}")
        if response["status"] == 200:
            data = response["data"]
            return {
                "city": city,
                "temp": data["temperature"],
                "summary": data["description"],
            }
        elif response["status"] == 404:
            raise ValueError(f"City not found: {city}")
        else:
            raise ConnectionError("API error")


class TestWeatherService(unittest.TestCase):
    """Use a mock API client to test the weather service."""

    def setUp(self):
        self.mock_client = Mock()
        self.service = WeatherService(self.mock_client)

    def test_get_forecast_success(self):
        self.mock_client.get.return_value = {
            "status": 200,
            "data": {
                "temperature": 22,
                "description": "Partly cloudy"
            }
        }
        result = self.service.get_forecast("London")
        self.assertEqual(result["temp"], 22)
        self.assertEqual(result["city"], "London")

    def test_get_forecast_city_not_found(self):
        self.mock_client.get.return_value = {"status": 404}
        with self.assertRaises(ValueError):
            self.service.get_forecast("Atlantis")

    def test_get_forecast_server_error(self):
        self.mock_client.get.return_value = {"status": 500}
        with self.assertRaises(ConnectionError):
            self.service.get_forecast("London")


# --- 5e. File Processor (Mocked) ---

def process_data_file(filepath, processor_func):
    """Read a file, process each line, return results."""
    results = []
    with open(filepath, 'r') as f:
        for line in f:
            stripped = line.strip()
            if stripped:
                results.append(processor_func(stripped))
    return results


class TestFileProcessor(unittest.TestCase):

    def test_process_lines(self):
        fake_file = StringIO("hello\nworld\n")
        with patch("builtins.open", return_value=fake_file):
            results = process_data_file(
                "test.txt", str.upper
            )
        self.assertEqual(results, ["HELLO", "WORLD"])

    def test_skip_empty_lines(self):
        fake_file = StringIO("hello\n\n\nworld\n")
        with patch("builtins.open", return_value=fake_file):
            results = process_data_file(
                "test.txt", str.upper
            )
        self.assertEqual(results, ["HELLO", "WORLD"])

    def test_custom_processor(self):
        fake_file = StringIO("1\n2\n3\n")
        with patch("builtins.open", return_value=fake_file):
            results = process_data_file("nums.txt", int)
        self.assertEqual(results, [1, 2, 3])


# --- 5f. Config Loader ---

class ConfigLoader:
    """Load config from files with defaults and validation."""

    DEFAULTS = {
        "host": "localhost",
        "port": 8080,
        "debug": False,
        "log_level": "INFO",
    }

    def __init__(self):
        self.config = dict(self.DEFAULTS)

    def load_from_dict(self, data):
        """Update config from a dictionary."""
        for key, value in data.items():
            if key not in self.DEFAULTS:
                raise KeyError(
                    f"Unknown config key: {key}"
                )
            self.config[key] = value

    def load_from_json_string(self, json_string):
        """Update config from a JSON string."""
        try:
            data = json.loads(json_string)
        except json.JSONDecodeError as e:
            raise ValueError(f"Invalid JSON: {e}")
        self.load_from_dict(data)

    def get(self, key, default=None):
        """Get a config value."""
        return self.config.get(key, default)

    def validate(self):
        """Validate the configuration."""
        errors = []
        if not isinstance(self.config["port"], int):
            errors.append("Port must be an integer")
        elif not 1 <= self.config["port"] <= 65535:
            errors.append(
                "Port must be between 1 and 65535"
            )
        if self.config["log_level"] not in (
            "DEBUG", "INFO", "WARNING", "ERROR"
        ):
            errors.append(
                f"Invalid log level: "
                f"{self.config['log_level']}"
            )
        return errors


class TestConfigLoader(unittest.TestCase):

    def setUp(self):
        self.loader = ConfigLoader()

    def test_defaults(self):
        self.assertEqual(self.loader.get("host"), "localhost")
        self.assertEqual(self.loader.get("port"), 8080)

    def test_load_from_dict(self):
        self.loader.load_from_dict(
            {"port": 3000, "debug": True}
        )
        self.assertEqual(self.loader.get("port"), 3000)
        self.assertTrue(self.loader.get("debug"))

    def test_unknown_key_raises(self):
        with self.assertRaises(KeyError):
            self.loader.load_from_dict(
                {"unknown_key": "value"}
            )

    def test_load_from_json(self):
        json_str = '{"host": "0.0.0.0", "port": 9090}'
        self.loader.load_from_json_string(json_str)
        self.assertEqual(self.loader.get("host"), "0.0.0.0")
        self.assertEqual(self.loader.get("port"), 9090)

    def test_invalid_json_raises(self):
        with self.assertRaises(ValueError):
            self.loader.load_from_json_string("not json")

    def test_validate_valid(self):
        errors = self.loader.validate()
        self.assertEqual(errors, [])

    def test_validate_invalid_port(self):
        self.loader.config["port"] = 99999
        errors = self.loader.validate()
        self.assertTrue(any("Port" in e for e in errors))

    def test_validate_invalid_log_level(self):
        self.loader.config["log_level"] = "VERBOSE"
        errors = self.loader.validate()
        self.assertTrue(
            any("log level" in e for e in errors)
        )


# ============================================================
# SECTION 6: Refactoring for Testability
# ============================================================
#
# Sometimes code is hard to test because it was written without
# testing in mind. This section shows HOW to refactor code to
# make it more testable.
#
# The key principles are:
#   1. Dependency Injection — Pass dependencies in
#   2. Extract Method — Break big functions into small pieces
#   3. Separate I/O from Logic — Pure logic is easier to test
#
# Analogy: It's like building a house. A well-designed house
# has accessible plumbing and wiring. A poorly designed house
# buries everything in concrete, making repairs impossible.
# ============================================================


# --- 6a. Dependency Injection ---
#
# BEFORE: Hard to test because it creates its own dependencies.
#
# class OrderProcessor:
#     def process(self, order):
#         db = DatabaseConnection()        # Hard-coded!
#         payment = PaymentGateway()       # Hard-coded!
#         db.save(order)
#         payment.charge(order.total)
#
# AFTER: Dependencies are injected — easy to mock!

class OrderProcessor:
    """Process orders using injected dependencies."""

    def __init__(self, database, payment_gateway):
        self.database = database
        self.payment_gateway = payment_gateway

    def process(self, order):
        """Process an order: validate, charge, save."""
        if order["total"] <= 0:
            raise ValueError("Order total must be positive")
        self.payment_gateway.charge(order["total"])
        self.database.save(order)
        return {
            "status": "completed",
            "order_id": order["id"],
        }


class TestOrderProcessor(unittest.TestCase):
    """With dependency injection, testing is clean."""

    def setUp(self):
        self.mock_db = Mock()
        self.mock_payment = Mock()
        self.processor = OrderProcessor(
            self.mock_db, self.mock_payment
        )

    def test_successful_order(self):
        order = {"id": 1, "total": 99.99}
        result = self.processor.process(order)
        self.assertEqual(result["status"], "completed")
        self.mock_payment.charge.assert_called_once_with(
            99.99
        )
        self.mock_db.save.assert_called_once_with(order)

    def test_invalid_order_total(self):
        order = {"id": 2, "total": 0}
        with self.assertRaises(ValueError):
            self.processor.process(order)
        self.mock_payment.charge.assert_not_called()
        self.mock_db.save.assert_not_called()

    def test_payment_failure_stops_processing(self):
        self.mock_payment.charge.side_effect = RuntimeError(
            "Payment declined"
        )
        order = {"id": 3, "total": 50}
        with self.assertRaises(RuntimeError):
            self.processor.process(order)
        self.mock_db.save.assert_not_called()


# --- 6b. Extract Method ---
#
# BEFORE: One giant function that does everything.
#
# def process_user_data(raw_data):
#     # 50 lines of parsing
#     # 30 lines of validation
#     # 20 lines of formatting
#     # 10 lines of saving
#     return result
#
# AFTER: Broken into small, testable pieces.

def parse_user_data(raw_data):
    """Parse raw user data string into a dict."""
    parts = raw_data.strip().split(",")
    if len(parts) != 3:
        raise ValueError(
            f"Expected 3 fields, got {len(parts)}"
        )
    return {
        "name": parts[0].strip(),
        "email": parts[1].strip(),
        "age": int(parts[2].strip()),
    }


def validate_user_data(data):
    """Validate parsed user data."""
    errors = []
    if not data["name"]:
        errors.append("Name is required")
    if "@" not in data["email"]:
        errors.append("Invalid email")
    if data["age"] < 0 or data["age"] > 150:
        errors.append("Invalid age")
    return errors


def format_user_data(data):
    """Format user data for display."""
    return (
        f"Name: {data['name']}, "
        f"Email: {data['email']}, "
        f"Age: {data['age']}"
    )


class TestExtractedMethods(unittest.TestCase):
    """Each small function is easy to test independently."""

    def test_parse_valid(self):
        result = parse_user_data(
            "Alice, alice@mail.com, 30"
        )
        self.assertEqual(result["name"], "Alice")
        self.assertEqual(
            result["email"], "alice@mail.com"
        )
        self.assertEqual(result["age"], 30)

    def test_parse_wrong_fields(self):
        with self.assertRaises(ValueError):
            parse_user_data("only,two")

    def test_validate_valid(self):
        data = {
            "name": "Alice",
            "email": "a@b.com",
            "age": 25,
        }
        errors = validate_user_data(data)
        self.assertEqual(errors, [])

    def test_validate_missing_name(self):
        data = {
            "name": "",
            "email": "a@b.com",
            "age": 25,
        }
        errors = validate_user_data(data)
        self.assertIn("Name is required", errors)

    def test_validate_bad_email(self):
        data = {
            "name": "Alice",
            "email": "nope",
            "age": 25,
        }
        errors = validate_user_data(data)
        self.assertIn("Invalid email", errors)

    def test_format(self):
        data = {
            "name": "Alice",
            "email": "a@b.com",
            "age": 25,
        }
        result = format_user_data(data)
        self.assertIn("Alice", result)
        self.assertIn("a@b.com", result)
        self.assertIn("25", result)


# --- 6c. Separate I/O from Logic ---
#
# BEFORE: Logic and I/O are mixed together.
#
# def analyze_sales():
#     with open("sales.csv") as f:     # I/O
#         data = csv.reader(f)
#         total = sum(row[2] for row in data)  # Logic
#     with open("report.txt", "w") as f:  # I/O
#         f.write(f"Total: {total}")   # I/O
#
# AFTER: Logic is separate from I/O.

def calculate_statistics(numbers):
    """Pure logic: calculate stats from a list of numbers."""
    if not numbers:
        return {
            "count": 0, "sum": 0, "avg": 0,
            "min": 0, "max": 0,
        }
    return {
        "count": len(numbers),
        "sum": sum(numbers),
        "avg": round(sum(numbers) / len(numbers), 2),
        "min": min(numbers),
        "max": max(numbers),
    }


def format_report(stats):
    """Pure logic: format statistics into a report string."""
    lines = [
        "=== Sales Report ===",
        f"Count: {stats['count']}",
        f"Total: ${stats['sum']:.2f}",
        f"Average: ${stats['avg']:.2f}",
        f"Min: ${stats['min']:.2f}",
        f"Max: ${stats['max']:.2f}",
    ]
    return "\n".join(lines)


class TestSeparateIOFromLogic(unittest.TestCase):
    """
    Now we can test the logic without touching any files!
    """

    def test_statistics_normal(self):
        stats = calculate_statistics(
            [10, 20, 30, 40, 50]
        )
        self.assertEqual(stats["count"], 5)
        self.assertEqual(stats["sum"], 150)
        self.assertEqual(stats["avg"], 30.0)
        self.assertEqual(stats["min"], 10)
        self.assertEqual(stats["max"], 50)

    def test_statistics_empty(self):
        stats = calculate_statistics([])
        self.assertEqual(stats["count"], 0)
        self.assertEqual(stats["sum"], 0)

    def test_statistics_single(self):
        stats = calculate_statistics([42])
        self.assertEqual(stats["count"], 1)
        self.assertEqual(stats["avg"], 42)

    def test_format_report(self):
        stats = {
            "count": 3, "sum": 300, "avg": 100.0,
            "min": 50, "max": 150,
        }
        report = format_report(stats)
        self.assertIn("Sales Report", report)
        self.assertIn("Count: 3", report)
        self.assertIn("$300.00", report)
        self.assertIn("$100.00", report)


# ============================================================
# EXERCISES
# ============================================================
#
# Try these exercises to practice what you learned!
#
# Exercise 1: Test a Temperature Converter Class
# -----------------------------------------------
# Create a TemperatureConverter class with methods:
#   celsius_to_fahrenheit(c), fahrenheit_to_celsius(f),
#   celsius_to_kelvin(c), kelvin_to_celsius(k)
# Write tests for each, including edge cases (absolute zero).
#
# Exercise 2: Mock a Payment Gateway
# -----------------------------------
# Create an OrderService that takes a payment_gateway dependency.
# Test that orders are processed correctly, that failed payments
# raise appropriate errors, and that refunds work.
#
# Exercise 3: Data-Driven Tests for a URL Parser
# ------------------------------------------------
# Write a function parse_url(url) that extracts protocol, domain,
# and path. Use subTest() with 10+ test URLs including edge cases.
#
# Exercise 4: Test a Decorator That Caches Results
# -------------------------------------------------
# Write a @cache decorator (like a simple memoize).
# Test that: results are cached, cache is used on repeat calls,
# different arguments get different cache entries.
#
# Exercise 5: Refactor and Test
# ------------------------------
# Take this hard-to-test function and refactor it:
#
#   def process_orders():
#       with open("orders.json") as f:
#           orders = json.load(f)
#       total = sum(
#           o["amount"] for o in orders
#           if o["status"] == "paid"
#       )
#       print(f"Total paid: ${total}")
#       with open("report.txt", "w") as f:
#           f.write(f"Total: ${total}")
#
# Split it into pure logic functions and I/O functions.
# Write tests for the pure logic parts.
# ============================================================


# ============================================================
# RUN ALL TESTS
# ============================================================
if __name__ == "__main__":
    unittest.main(verbosity=2)
