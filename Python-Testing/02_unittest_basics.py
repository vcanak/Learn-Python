"""
=============================================================
  UNITTEST BASICS — Python's Built-in Testing Framework
=============================================================

This module covers:
  - unittest.TestCase class
  - All major assert methods (with examples)
  - setUp / tearDown fixtures
  - Testing exceptions
  - Skipping tests
  - Test organization and discovery

REAL-WORLD ANALOGY:
  unittest is like a standardized quality inspection system.
  Every inspector (TestCase) follows the same checklist format,
  uses the same tools (assert methods), and prepares the
  workspace before each inspection (setUp) and cleans up
  after (tearDown).

WHY unittest?
  - Built into Python — no installation needed!
  - Industry standard — used in millions of Python projects
  - Rich assert methods for every comparison type
  - Automatic test discovery and reporting
"""

import unittest
import math


# =============================================================
# CODE TO TEST (our subjects)
# =============================================================

class Calculator:
    """Simple calculator for testing practice."""

    def __init__(self):
        self.history = []

    def add(self, a, b):
        result = a + b
        self.history.append(f"{a} + {b} = {result}")
        return result

    def subtract(self, a, b):
        result = a - b
        self.history.append(f"{a} - {b} = {result}")
        return result

    def multiply(self, a, b):
        result = a * b
        self.history.append(f"{a} * {b} = {result}")
        return result

    def divide(self, a, b):
        if b == 0:
            raise ZeroDivisionError("Cannot divide by zero")
        result = a / b
        self.history.append(f"{a} / {b} = {result}")
        return result

    def clear_history(self):
        self.history.clear()


def is_prime(n):
    """Check if n is a prime number."""
    if n < 2:
        return False
    for i in range(2, int(n ** 0.5) + 1):
        if n % i == 0:
            return False
    return True


def parse_name(full_name):
    """Parse 'First Last' into a dict."""
    if not full_name or not full_name.strip():
        raise ValueError("Name cannot be empty")
    parts = full_name.strip().split()
    if len(parts) < 2:
        raise ValueError("Must provide first and last name")
    return {"first": parts[0], "last": parts[-1]}


# =============================================================
# SECTION 1 — GETTING STARTED WITH UNITTEST
# =============================================================
#
# To write a unittest:
#   1. Import unittest
#   2. Create a class that inherits from unittest.TestCase
#   3. Write methods that start with "test_"
#   4. Use self.assert* methods to check results
#   5. Run with unittest.main()
#
# ANALOGY: Each TestCase class is a "test suite" — a group
# of related inspections. Each test_ method is one inspection.


class TestBasicExample(unittest.TestCase):
    """
    Your first unittest!

    This class demonstrates the basic structure.
    Each method starting with 'test_' is automatically
    discovered and run by unittest.
    """

    def test_addition(self):
        """Test that 2 + 2 equals 4."""
        # This is the simplest possible test
        self.assertEqual(2 + 2, 4)

    def test_string_upper(self):
        """Test string upper() method."""
        self.assertEqual("hello".upper(), "HELLO")

    def test_list_append(self):
        """Test that append adds to list."""
        my_list = [1, 2, 3]
        my_list.append(4)
        self.assertEqual(my_list, [1, 2, 3, 4])
        self.assertEqual(len(my_list), 4)


# =============================================================
# SECTION 2 — ASSERT METHODS (THE KEY SECTION)
# =============================================================
#
# unittest provides many assert methods. Each one gives
# clear error messages when the test fails.
#
# RULE: Always use the MOST SPECIFIC assert method.
#   BAD:  assertTrue(a == b)    → "AssertionError: False"
#   GOOD: assertEqual(a, b)    → "AssertionError: 3 != 5"
#
# The specific method gives a MUCH better error message!


class TestEqualityAsserts(unittest.TestCase):
    """assertEqual / assertNotEqual — for checking values."""

    def test_assertEqual_integers(self):
        """assertEqual checks that two values are equal."""
        self.assertEqual(2 + 3, 5)
        self.assertEqual(10 - 7, 3)

    def test_assertEqual_strings(self):
        """Works with strings too."""
        self.assertEqual("hello" + " " + "world", "hello world")
        self.assertEqual("HELLO".lower(), "hello")

    def test_assertEqual_lists(self):
        """Works with lists — checks all elements."""
        self.assertEqual([1, 2, 3], [1, 2, 3])
        self.assertEqual(sorted([3, 1, 2]), [1, 2, 3])

    def test_assertEqual_dicts(self):
        """Works with dicts — checks all key-value pairs."""
        self.assertEqual({"a": 1, "b": 2}, {"b": 2, "a": 1})

    def test_assertNotEqual(self):
        """assertNotEqual checks values are different."""
        self.assertNotEqual(2 + 2, 5)
        self.assertNotEqual("hello", "world")


class TestBooleanAsserts(unittest.TestCase):
    """assertTrue / assertFalse — for boolean checks."""

    def test_assertTrue(self):
        """assertTrue checks that value is truthy."""
        self.assertTrue(10 > 5)
        self.assertTrue("hello")  # non-empty string is truthy
        self.assertTrue([1, 2])   # non-empty list is truthy
        self.assertTrue(is_prime(7))

    def test_assertFalse(self):
        """assertFalse checks that value is falsy."""
        self.assertFalse(5 > 10)
        self.assertFalse("")      # empty string is falsy
        self.assertFalse([])      # empty list is falsy
        self.assertFalse(is_prime(4))


class TestIdentityAsserts(unittest.TestCase):
    """assertIs / assertIsNone — for identity checks."""

    def test_assertIs(self):
        """assertIs checks that two refs point to SAME object."""
        # Python caches small integers, so:
        a = None
        self.assertIs(a, None)

    def test_assertIsNot(self):
        """assertIsNot checks different objects."""
        a = [1, 2, 3]
        b = [1, 2, 3]
        # Equal values, but different objects in memory!
        self.assertEqual(a, b)    # same VALUE
        self.assertIsNot(a, b)    # different OBJECTS

    def test_assertIsNone(self):
        """assertIsNone is the proper way to check for None."""
        result = None
        self.assertIsNone(result)
        # BETTER than: assertTrue(result is None)
        # BETTER than: assertEqual(result, None)

    def test_assertIsNotNone(self):
        result = "something"
        self.assertIsNotNone(result)


class TestMembershipAsserts(unittest.TestCase):
    """assertIn / assertNotIn — for membership checks."""

    def test_assertIn_list(self):
        """Check if item is in a list."""
        fruits = ["apple", "banana", "cherry"]
        self.assertIn("banana", fruits)

    def test_assertIn_string(self):
        """Check if substring is in a string."""
        message = "Hello, World!"
        self.assertIn("World", message)

    def test_assertIn_dict(self):
        """Check if key is in a dict."""
        config = {"debug": True, "port": 8080}
        self.assertIn("debug", config)

    def test_assertNotIn(self):
        """Check that item is NOT present."""
        numbers = [1, 2, 3, 4, 5]
        self.assertNotIn(6, numbers)


class TestTypeAsserts(unittest.TestCase):
    """assertIsInstance — for type checking."""

    def test_assertIsInstance(self):
        """Check that object is of a specific type."""
        self.assertIsInstance(42, int)
        self.assertIsInstance("hello", str)
        self.assertIsInstance([1, 2], list)
        self.assertIsInstance(3.14, float)

    def test_assertIsInstance_inheritance(self):
        """Works with inheritance too!"""
        self.assertIsInstance(True, int)  # bool is subclass of int
        self.assertIsInstance(42, (int, float))  # tuple of types

    def test_assertNotIsInstance(self):
        self.assertNotIsInstance("hello", int)


class TestNumericAsserts(unittest.TestCase):
    """Numeric comparison asserts."""

    def test_assertAlmostEqual(self):
        """
        assertAlmostEqual — for floating point comparison.

        WHY: 0.1 + 0.2 != 0.3 in floating point!
        This checks within 7 decimal places by default.
        """
        self.assertAlmostEqual(0.1 + 0.2, 0.3)
        self.assertAlmostEqual(1/3, 0.3333, places=4)
        self.assertAlmostEqual(math.pi, 3.14159, places=5)

    def test_assertGreater(self):
        """assertGreater: a > b."""
        self.assertGreater(10, 5)
        self.assertGreater(len("hello"), 0)

    def test_assertLess(self):
        """assertLess: a < b."""
        self.assertLess(5, 10)

    def test_assertGreaterEqual(self):
        """assertGreaterEqual: a >= b."""
        self.assertGreaterEqual(10, 10)
        self.assertGreaterEqual(10, 5)

    def test_assertLessEqual(self):
        """assertLessEqual: a <= b."""
        self.assertLessEqual(5, 5)
        self.assertLessEqual(5, 10)


class TestCollectionAsserts(unittest.TestCase):
    """Collection-specific asserts."""

    def test_assertCountEqual(self):
        """
        assertCountEqual: same elements, ANY order.

        VERY USEFUL when order doesn't matter!
        """
        self.assertCountEqual([1, 2, 3], [3, 2, 1])
        self.assertCountEqual("abc", "cba")
        self.assertCountEqual([1, 1, 2], [2, 1, 1])

    def test_assertRegex(self):
        """assertRegex: string matches a regex pattern."""
        email = "user@example.com"
        self.assertRegex(email, r".+@.+\..+")

        phone = "123-456-7890"
        self.assertRegex(phone, r"\d{3}-\d{3}-\d{4}")

    def test_assertNotRegex(self):
        """assertNotRegex: string does NOT match pattern."""
        text = "hello world"
        self.assertNotRegex(text, r"\d+")  # no digits


# =============================================================
# SECTION 3 — setUp AND tearDown
# =============================================================
#
# setUp() runs BEFORE each test method.
# tearDown() runs AFTER each test method.
#
# ANALOGY: Think of a restaurant:
#   setUp = set the table (plates, glasses, napkins)
#   test  = serve and eat the meal
#   tearDown = clear the table and wash dishes
#
# Each test gets a FRESH setup — tests don't affect each other!


class TestCalculatorWithSetUp(unittest.TestCase):
    """
    Demonstrates setUp and tearDown.

    setUp creates a fresh Calculator before EACH test,
    so tests are completely independent.
    """

    def setUp(self):
        """Called before EACH test method."""
        # Create a fresh calculator for each test
        self.calc = Calculator()

    def tearDown(self):
        """Called after EACH test method (even if test fails)."""
        # Clean up resources (in this case, nothing to clean)
        pass

    def test_add(self):
        """Test addition with fresh calculator."""
        self.assertEqual(self.calc.add(2, 3), 5)
        self.assertEqual(len(self.calc.history), 1)

    def test_subtract(self):
        """Each test gets its OWN calculator (fresh history)."""
        self.assertEqual(self.calc.subtract(10, 3), 7)
        # History has only 1 entry (not 2!) because setUp
        # creates a NEW calculator for each test
        self.assertEqual(len(self.calc.history), 1)

    def test_multiply(self):
        self.assertEqual(self.calc.multiply(4, 5), 20)

    def test_divide(self):
        self.assertEqual(self.calc.divide(10, 2), 5.0)

    def test_history_tracking(self):
        """Test that multiple operations are tracked."""
        self.calc.add(1, 2)
        self.calc.multiply(3, 4)
        self.calc.subtract(10, 5)
        self.assertEqual(len(self.calc.history), 3)

    def test_clear_history(self):
        self.calc.add(1, 2)
        self.calc.clear_history()
        self.assertEqual(len(self.calc.history), 0)


class TestWithSetUpClass(unittest.TestCase):
    """
    setUpClass runs ONCE for the entire class.
    Use for expensive operations (database connections, etc.)

    setUp/tearDown = per test (most common)
    setUpClass/tearDownClass = per class (expensive operations)
    """

    @classmethod
    def setUpClass(cls):
        """Called ONCE before all tests in this class."""
        # Imagine this is an expensive database connection
        cls.shared_data = list(range(100))

    @classmethod
    def tearDownClass(cls):
        """Called ONCE after all tests in this class."""
        cls.shared_data = None

    def test_data_exists(self):
        self.assertEqual(len(self.shared_data), 100)

    def test_data_first_element(self):
        self.assertEqual(self.shared_data[0], 0)

    def test_data_last_element(self):
        self.assertEqual(self.shared_data[-1], 99)


# =============================================================
# SECTION 4 — TEST ORGANIZATION
# =============================================================
#
# NAMING CONVENTIONS:
#   File:   test_calculator.py or calculator_test.py
#   Class:  TestCalculator, TestCalculatorDivision
#   Method: test_divide_by_zero_raises_error
#
# STRUCTURE:
#   tests/
#   ├── __init__.py
#   ├── test_calculator.py
#   ├── test_utils.py
#   └── test_models.py
#
# RUNNING TESTS:
#   python -m unittest                        # discover all
#   python -m unittest test_module            # specific module
#   python -m unittest test_module.TestClass  # specific class
#   python -m unittest test_module.TestClass.test_method  # one test

class TestOrganizationDemo(unittest.TestCase):
    """
    Group related tests in a class.

    This class tests the parse_name function.
    All tests are related to name parsing.
    """

    def test_parse_simple_name(self):
        result = parse_name("John Doe")
        self.assertEqual(result["first"], "John")
        self.assertEqual(result["last"], "Doe")

    def test_parse_name_with_middle(self):
        result = parse_name("John Michael Doe")
        self.assertEqual(result["first"], "John")
        self.assertEqual(result["last"], "Doe")

    def test_parse_name_with_spaces(self):
        result = parse_name("  John Doe  ")
        self.assertEqual(result["first"], "John")
        self.assertEqual(result["last"], "Doe")


# =============================================================
# SECTION 5 — TESTING EXCEPTIONS
# =============================================================
#
# Testing that code RAISES the right exception is just as
# important as testing that it returns the right value.
#
# Two ways to test exceptions:
#   1. assertRaises(ExceptionType, callable, args)
#   2. with self.assertRaises(ExceptionType):  (context manager)
#
# The context manager is more readable and lets you check
# the exception message.


class TestExceptions(unittest.TestCase):
    """Demonstrates testing exceptions."""

    def setUp(self):
        self.calc = Calculator()

    def test_divide_by_zero_raises(self):
        """Method 1: assertRaises as a direct call."""
        self.assertRaises(
            ZeroDivisionError,
            self.calc.divide,
            10, 0
        )

    def test_divide_by_zero_context_manager(self):
        """Method 2: assertRaises as context manager (preferred)."""
        with self.assertRaises(ZeroDivisionError):
            self.calc.divide(10, 0)

    def test_divide_by_zero_message(self):
        """Check the exception message too!"""
        with self.assertRaises(ZeroDivisionError) as ctx:
            self.calc.divide(10, 0)
        self.assertIn("zero", str(ctx.exception).lower())

    def test_parse_empty_name_raises(self):
        with self.assertRaises(ValueError):
            parse_name("")

    def test_parse_single_name_raises(self):
        with self.assertRaises(ValueError) as ctx:
            parse_name("Madonna")
        self.assertIn("first and last", str(ctx.exception))

    def test_parse_none_raises(self):
        """Testing with None input."""
        with self.assertRaises((ValueError, AttributeError)):
            parse_name(None)


# =============================================================
# SECTION 6 — SKIPPING TESTS
# =============================================================
#
# Sometimes you need to skip tests:
#   - Feature not implemented yet
#   - Platform-specific test (Windows only, etc.)
#   - Known bug waiting for fix
#   - Requires external service that's down


class TestSkipping(unittest.TestCase):
    """Demonstrates skipping tests."""

    @unittest.skip("Demonstrating skip — not a real test")
    def test_skipped(self):
        """This test will be skipped."""
        self.fail("This should never run")

    @unittest.skipIf(
        not hasattr(math, "isqrt"),
        "math.isqrt not available (Python < 3.8)"
    )
    def test_isqrt(self):
        """Only runs if math.isqrt exists."""
        self.assertEqual(math.isqrt(16), 4)
        self.assertEqual(math.isqrt(15), 3)

    @unittest.skipUnless(
        hasattr(str, "removeprefix"),
        "str.removeprefix requires Python 3.9+"
    )
    def test_removeprefix(self):
        """Only runs on Python 3.9+."""
        self.assertEqual("HelloWorld".removeprefix("Hello"), "World")

    @unittest.expectedFailure
    def test_known_bug(self):
        """
        Mark a test that is EXPECTED to fail.
        Useful for documenting known bugs.
        If it passes, it's marked as unexpected success.
        """
        # This is a "known bug" — we expect failure
        self.assertEqual(0.1 + 0.2, 0.3)  # floating point!


# =============================================================
# SECTION 7 — ASSERT METHODS SUMMARY
# =============================================================

class TestAssertSummary(unittest.TestCase):
    """
    Quick reference for all assert methods.

    | Method                   | Checks              |
    |--------------------------|----------------------|
    | assertEqual(a, b)        | a == b               |
    | assertNotEqual(a, b)     | a != b               |
    | assertTrue(x)            | bool(x) is True      |
    | assertFalse(x)           | bool(x) is False     |
    | assertIs(a, b)           | a is b               |
    | assertIsNot(a, b)        | a is not b           |
    | assertIsNone(x)          | x is None            |
    | assertIsNotNone(x)       | x is not None        |
    | assertIn(a, b)           | a in b               |
    | assertNotIn(a, b)        | a not in b           |
    | assertIsInstance(a, b)   | isinstance(a, b)     |
    | assertRaises(exc)        | raises exc           |
    | assertAlmostEqual(a, b)  | round(a-b, 7) == 0   |
    | assertGreater(a, b)      | a > b                |
    | assertLess(a, b)         | a < b                |
    | assertRegex(s, r)        | re.search(r, s)      |
    | assertCountEqual(a, b)   | same elements        |
    """

    def test_summary_placeholder(self):
        """This test exists so the class runs."""
        self.assertTrue(True)


# =============================================================
#  EXERCISES
# =============================================================
"""
EXERCISE 1 — Test is_prime
Create TestIsPrime class with tests for:
  - Small primes (2, 3, 5, 7)
  - Non-primes (0, 1, 4, 6, 8, 9)
  - Larger primes (97, 101)
  - Negative numbers
  Use appropriate assert methods for each.

EXERCISE 2 — Test a String Utility
Create a function and test class for:
  def title_case(text): return text.title()
  Test with: "hello world", "HELLO", "", "already Title"

EXERCISE 3 — Test with setUp
Create TestShoppingCart class that:
  - Uses setUp to create a fresh cart
  - Tests: add_item, remove_item, get_total, is_empty
  - Tests edge cases: remove non-existent item, empty cart total

EXERCISE 4 — Test Exceptions
Create TestInputValidation class that tests:
  - int("not a number") raises ValueError
  - "abc"[10] raises IndexError
  - {"a": 1}["b"] raises KeyError
  - Check exception messages using context manager

EXERCISE 5 — Complete Test Suite
Create a full test suite for this class:

  class BankAccount:
      def __init__(self, owner, balance=0):
          self.owner = owner
          self.balance = balance
      def deposit(self, amount):
          if amount <= 0: raise ValueError("Amount must be positive")
          self.balance += amount
      def withdraw(self, amount):
          if amount <= 0: raise ValueError("Amount must be positive")
          if amount > self.balance: raise ValueError("Insufficient funds")
          self.balance -= amount
      def __str__(self):
          return f"{self.owner}: ${self.balance:.2f}"

  Write at least 8 tests covering happy paths and error cases.
"""


# --- Exercise Solutions ---

class TestIsPrime(unittest.TestCase):
    """Exercise 1 Solution."""

    def test_small_primes(self):
        for p in [2, 3, 5, 7, 11, 13]:
            self.assertTrue(is_prime(p), f"{p} should be prime")

    def test_non_primes(self):
        for n in [0, 1, 4, 6, 8, 9, 10]:
            self.assertFalse(is_prime(n), f"{n} should not be prime")

    def test_larger_primes(self):
        self.assertTrue(is_prime(97))
        self.assertTrue(is_prime(101))

    def test_negative_numbers(self):
        self.assertFalse(is_prime(-1))
        self.assertFalse(is_prime(-7))


class BankAccount:
    """For Exercise 5."""

    def __init__(self, owner, balance=0):
        self.owner = owner
        self.balance = balance

    def deposit(self, amount):
        if amount <= 0:
            raise ValueError("Amount must be positive")
        self.balance += amount

    def withdraw(self, amount):
        if amount <= 0:
            raise ValueError("Amount must be positive")
        if amount > self.balance:
            raise ValueError("Insufficient funds")
        self.balance -= amount


class TestBankAccount(unittest.TestCase):
    """Exercise 5 Solution."""

    def setUp(self):
        self.account = BankAccount("Alice", 100)

    def test_initial_balance(self):
        self.assertEqual(self.account.balance, 100)

    def test_initial_owner(self):
        self.assertEqual(self.account.owner, "Alice")

    def test_deposit(self):
        self.account.deposit(50)
        self.assertEqual(self.account.balance, 150)

    def test_withdraw(self):
        self.account.withdraw(30)
        self.assertEqual(self.account.balance, 70)

    def test_withdraw_all(self):
        self.account.withdraw(100)
        self.assertEqual(self.account.balance, 0)

    def test_deposit_negative_raises(self):
        with self.assertRaises(ValueError):
            self.account.deposit(-10)

    def test_withdraw_negative_raises(self):
        with self.assertRaises(ValueError):
            self.account.withdraw(-10)

    def test_overdraft_raises(self):
        with self.assertRaises(ValueError) as ctx:
            self.account.withdraw(200)
        self.assertIn("Insufficient", str(ctx.exception))

    def test_zero_initial_balance(self):
        acc = BankAccount("Bob")
        self.assertEqual(acc.balance, 0)


if __name__ == "__main__":
    unittest.main(verbosity=2)
