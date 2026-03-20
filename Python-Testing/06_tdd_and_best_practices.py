"""
===============================================================================
                  TDD (TEST-DRIVEN DEVELOPMENT) & BEST PRACTICES
===============================================================================

Author : Ders Serisi
Topic  : TDD Methodology, Testing Best Practices, Code Coverage,
         Anti-Patterns, and Real-World Project Organization
Level  : Intermediate to Advanced

This module covers:
  1. TDD Deep Dive - Full Red-Green-Refactor workflow
  2. TDD Example: Password Validator
  3. TDD Example: Shopping Cart
  4. Testing Best Practices
  5. Code Coverage
  6. Testing Anti-Patterns
  7. Organizing a Real Test Suite
  8. Complete TDD Project: URL Shortener
  9. Exercises with Solutions

Real-World Analogy:
  Think of TDD like building a house with blueprints FIRST. Before you lay
  a single brick, you draw the blueprint (write the test). Then you build
  just enough to match the blueprint (write the code). Finally, you improve
  the structure without changing the blueprint (refactor). This way, every
  part of your house is intentional and verified.
===============================================================================
"""

import unittest
import string
import hashlib


# =============================================================================
# SECTION 1: TDD DEEP DIVE
# =============================================================================
#
# What is TDD?
# -------------
# Test-Driven Development is a software development methodology where you
# write tests BEFORE writing the production code. It follows a strict cycle:
#
#   1. RED   - Write a failing test (the test defines what you WANT)
#   2. GREEN - Write the MINIMUM code to make the test pass
#   3. REFACTOR - Clean up the code while keeping tests green
#
# The Three Laws of TDD (Robert C. Martin):
# ------------------------------------------
# Law 1: You shall not write production code unless you have a failing test.
# Law 2: You shall not write more of a test than is sufficient to fail.
# Law 3: You shall not write more production code than is sufficient to pass.
#
# Analogy:
#   Imagine you are a chef creating a new recipe.
#   - RED: You describe what the dish should taste like (the test).
#   - GREEN: You cook just enough to match that description.
#   - REFACTOR: You optimize your cooking process without changing the taste.
#
# Why TDD?
# ---------
# - Forces you to think about the API/interface BEFORE implementation
# - Produces code that is testable by design
# - Acts as living documentation
# - Gives confidence to refactor
# - Catches regressions immediately
# - Results in smaller, more focused functions
#
# ---- Complete Example: Building a Stack with TDD ----
#
# A Stack is a Last-In-First-Out (LIFO) data structure.
# Think of it like a stack of plates: you add plates on top and
# remove from the top.
#
# We will build it step by step using TDD cycles.
#
# CYCLE 1 - RED: A new stack should be empty
# CYCLE 1 - GREEN: Create Stack class with is_empty returning True
# CYCLE 1 - REFACTOR: Nothing to refactor yet
#
# CYCLE 2 - RED: Push an item, stack should not be empty
# CYCLE 2 - GREEN: Implement push and update is_empty
# CYCLE 2 - REFACTOR: Clean up if needed
#
# CYCLE 3 - RED: Pop should return the last pushed item
# CYCLE 3 - GREEN: Implement pop
# CYCLE 3 - REFACTOR: Clean up
#
# CYCLE 4 - RED: Peek should return top without removing
# CYCLE 4 - GREEN: Implement peek
# CYCLE 4 - REFACTOR: Clean up
#
# CYCLE 5 - RED: Pop on empty stack should raise an error
# CYCLE 5 - GREEN: Add the check
# CYCLE 5 - REFACTOR: Final cleanup


class Stack:
    """
    A simple stack (LIFO) data structure built entirely with TDD.

    Each method was driven by a failing test first.
    """

    def __init__(self):
        """Initialize an empty stack."""
        self._items = []

    def is_empty(self):
        """Return True if the stack has no items."""
        return len(self._items) == 0

    def push(self, item):
        """Push an item onto the top of the stack."""
        self._items.append(item)

    def pop(self):
        """
        Remove and return the top item.

        Raises:
            IndexError: If the stack is empty.
        """
        if self.is_empty():
            raise IndexError("Cannot pop from an empty stack")
        return self._items.pop()

    def peek(self):
        """
        Return the top item without removing it.

        Raises:
            IndexError: If the stack is empty.
        """
        if self.is_empty():
            raise IndexError("Cannot peek at an empty stack")
        return self._items[-1]

    def size(self):
        """Return the number of items in the stack."""
        return len(self._items)


class TestStackTDD(unittest.TestCase):
    """
    Tests for the Stack class, written in TDD order.

    Each test method corresponds to a TDD cycle.
    """

    # --- CYCLE 1: A new stack should be empty ---
    def test_new_stack_is_empty(self):
        """RED -> GREEN: A freshly created stack must be empty."""
        stack = Stack()
        self.assertTrue(stack.is_empty())

    # --- CYCLE 2: After push, stack is not empty ---
    def test_push_makes_stack_not_empty(self):
        """RED -> GREEN: Pushing an item means the stack is no longer empty."""
        stack = Stack()
        stack.push(42)
        self.assertFalse(stack.is_empty())

    # --- CYCLE 3: Pop returns the last pushed item ---
    def test_pop_returns_last_pushed_item(self):
        """RED -> GREEN: Pop should return the most recently pushed item."""
        stack = Stack()
        stack.push("hello")
        result = stack.pop()
        self.assertEqual(result, "hello")

    def test_pop_returns_items_in_lifo_order(self):
        """Pop multiple items and verify LIFO ordering."""
        stack = Stack()
        stack.push(1)
        stack.push(2)
        stack.push(3)
        self.assertEqual(stack.pop(), 3)
        self.assertEqual(stack.pop(), 2)
        self.assertEqual(stack.pop(), 1)

    # --- CYCLE 4: Peek returns top without removing ---
    def test_peek_returns_top_item(self):
        """RED -> GREEN: Peek should return top item."""
        stack = Stack()
        stack.push("top")
        self.assertEqual(stack.peek(), "top")

    def test_peek_does_not_remove_item(self):
        """Peek should not change the stack size."""
        stack = Stack()
        stack.push("item")
        stack.peek()
        self.assertFalse(stack.is_empty())
        self.assertEqual(stack.size(), 1)

    # --- CYCLE 5: Error handling for empty stack ---
    def test_pop_on_empty_stack_raises_error(self):
        """RED -> GREEN: Popping from empty stack should raise IndexError."""
        stack = Stack()
        with self.assertRaises(IndexError):
            stack.pop()

    def test_peek_on_empty_stack_raises_error(self):
        """Peeking at empty stack should raise IndexError."""
        stack = Stack()
        with self.assertRaises(IndexError):
            stack.peek()

    # --- REFACTOR CYCLE: size method ---
    def test_size_of_empty_stack_is_zero(self):
        """Size of a new stack should be zero."""
        stack = Stack()
        self.assertEqual(stack.size(), 0)

    def test_size_increases_after_push(self):
        """Each push should increase the size by one."""
        stack = Stack()
        stack.push("a")
        stack.push("b")
        self.assertEqual(stack.size(), 2)

    def test_size_decreases_after_pop(self):
        """Each pop should decrease the size by one."""
        stack = Stack()
        stack.push("a")
        stack.push("b")
        stack.pop()
        self.assertEqual(stack.size(), 1)


# =============================================================================
# SECTION 2: TDD EXAMPLE - PASSWORD VALIDATOR
# =============================================================================
#
# Requirements (each becomes a TDD cycle):
#   1. Password must be at least 8 characters long
#   2. Password must contain at least one uppercase letter
#   3. Password must contain at least one lowercase letter
#   4. Password must contain at least one digit
#   5. Password must contain at least one special character
#
# Analogy:
#   Think of a password validator like a bouncer at a club. The bouncer has
#   a checklist: Are you old enough? (length) Do you have an ID? (uppercase)
#   Do you have a ticket? (lowercase) etc. Each check is independent, and
#   you must pass ALL checks to get in.
#
# Notice how TDD naturally leads to a clean, modular design. Each requirement
# maps to one test and one small piece of logic.


class PasswordValidator:
    """
    Validates passwords against a set of rules.

    Built with TDD - each rule was added one at a time,
    driven by a failing test.
    """

    SPECIAL_CHARACTERS = set(string.punctuation)
    MIN_LENGTH = 8

    def validate(self, password):
        """
        Validate the password against all rules.

        Args:
            password: The password string to validate.

        Returns:
            tuple: (is_valid: bool, errors: list of str)
        """
        errors = []

        if len(password) < self.MIN_LENGTH:
            errors.append(
                f"Password must be at least {self.MIN_LENGTH} characters"
            )

        if not any(c.isupper() for c in password):
            errors.append(
                "Password must contain at least one uppercase letter"
            )

        if not any(c.islower() for c in password):
            errors.append(
                "Password must contain at least one lowercase letter"
            )

        if not any(c.isdigit() for c in password):
            errors.append(
                "Password must contain at least one digit"
            )

        if not any(c in self.SPECIAL_CHARACTERS for c in password):
            errors.append(
                "Password must contain at least one special character"
            )

        return (len(errors) == 0, errors)

    def is_valid(self, password):
        """Convenience method: returns only the boolean."""
        valid, _ = self.validate(password)
        return valid


class TestPasswordValidatorTDD(unittest.TestCase):
    """
    TDD tests for PasswordValidator.

    Each test was written BEFORE the corresponding validation logic.
    """

    def setUp(self):
        """Create a fresh validator for each test."""
        self.validator = PasswordValidator()

    # --- TDD Cycle 1: Minimum length ---
    def test_short_password_is_invalid(self):
        """Passwords shorter than 8 chars should fail."""
        valid, errors = self.validator.validate("Ab1!xyz")
        self.assertFalse(valid)
        self.assertIn(
            "Password must be at least 8 characters",
            errors
        )

    def test_exact_minimum_length_is_valid(self):
        """Password with exactly 8 chars (meeting all rules) should pass."""
        valid, _ = self.validator.validate("Abcdef1!")
        self.assertTrue(valid)

    # --- TDD Cycle 2: Uppercase requirement ---
    def test_no_uppercase_is_invalid(self):
        """Password without uppercase letters should fail."""
        valid, errors = self.validator.validate("abcdefg1!")
        self.assertFalse(valid)
        self.assertIn(
            "Password must contain at least one uppercase letter",
            errors
        )

    # --- TDD Cycle 3: Lowercase requirement ---
    def test_no_lowercase_is_invalid(self):
        """Password without lowercase letters should fail."""
        valid, errors = self.validator.validate("ABCDEFG1!")
        self.assertFalse(valid)
        self.assertIn(
            "Password must contain at least one lowercase letter",
            errors
        )

    # --- TDD Cycle 4: Digit requirement ---
    def test_no_digit_is_invalid(self):
        """Password without digits should fail."""
        valid, errors = self.validator.validate("Abcdefgh!")
        self.assertFalse(valid)
        self.assertIn(
            "Password must contain at least one digit",
            errors
        )

    # --- TDD Cycle 5: Special character requirement ---
    def test_no_special_char_is_invalid(self):
        """Password without special characters should fail."""
        valid, errors = self.validator.validate("Abcdefg1x")
        self.assertFalse(valid)
        self.assertIn(
            "Password must contain at least one special character",
            errors
        )

    # --- Combined / edge case tests ---
    def test_valid_password_passes_all_checks(self):
        """A strong password should pass validation."""
        self.assertTrue(self.validator.is_valid("MyP@ssw0rd"))

    def test_empty_password_returns_all_errors(self):
        """Empty password should trigger all validation errors."""
        valid, errors = self.validator.validate("")
        self.assertFalse(valid)
        self.assertEqual(len(errors), 5)

    def test_multiple_errors_returned_together(self):
        """All failing rules should be reported at once."""
        valid, errors = self.validator.validate("abc")
        self.assertFalse(valid)
        self.assertTrue(len(errors) >= 3)


# =============================================================================
# SECTION 3: TDD EXAMPLE - SHOPPING CART
# =============================================================================
#
# A more complex TDD example using OOP.
#
# Features to build with TDD:
#   1. Add items to cart (name, price, quantity)
#   2. Remove items from cart
#   3. Calculate total
#   4. Apply percentage discount
#   5. Enforce quantity limits (max 99 per item)
#
# Analogy:
#   Building a shopping cart with TDD is like assembling furniture with
#   instructions. You look at step 1 (the test), attach the piece (the code),
#   verify it holds (run test), then move to the next step.


class CartItem:
    """Represents a single item in the shopping cart."""

    def __init__(self, name, price, quantity=1):
        if price < 0:
            raise ValueError("Price cannot be negative")
        if quantity < 1:
            raise ValueError("Quantity must be at least 1")
        if quantity > 99:
            raise ValueError("Quantity cannot exceed 99")
        self.name = name
        self.price = price
        self.quantity = quantity

    @property
    def subtotal(self):
        """Calculate the subtotal for this item."""
        return round(self.price * self.quantity, 2)


class ShoppingCart:
    """
    A shopping cart that holds items, calculates totals,
    and applies discounts. Built entirely with TDD.
    """

    MAX_QUANTITY = 99

    def __init__(self):
        """Initialize an empty shopping cart."""
        self._items = {}
        self._discount_percent = 0

    def add_item(self, name, price, quantity=1):
        """
        Add an item to the cart or increase its quantity.

        Args:
            name: Item name (used as identifier).
            price: Price per unit.
            quantity: Number of units to add.

        Raises:
            ValueError: If price is negative, quantity < 1, or > 99 total.
        """
        if price < 0:
            raise ValueError("Price cannot be negative")
        if quantity < 1:
            raise ValueError("Quantity must be at least 1")

        if name in self._items:
            new_qty = self._items[name].quantity + quantity
            if new_qty > self.MAX_QUANTITY:
                raise ValueError(
                    f"Total quantity cannot exceed {self.MAX_QUANTITY}"
                )
            self._items[name].quantity = new_qty
        else:
            if quantity > self.MAX_QUANTITY:
                raise ValueError(
                    f"Quantity cannot exceed {self.MAX_QUANTITY}"
                )
            self._items[name] = CartItem(name, price, quantity)

    def remove_item(self, name):
        """
        Remove an item completely from the cart.

        Raises:
            KeyError: If item not in cart.
        """
        if name not in self._items:
            raise KeyError(f"Item '{name}' not found in cart")
        del self._items[name]

    def get_item_count(self):
        """Return the number of distinct items in the cart."""
        return len(self._items)

    def get_total_quantity(self):
        """Return the total quantity of all items."""
        return sum(item.quantity for item in self._items.values())

    def get_subtotal(self):
        """Calculate the subtotal before discount."""
        return round(
            sum(item.subtotal for item in self._items.values()), 2
        )

    def apply_discount(self, percent):
        """
        Apply a percentage discount to the cart.

        Args:
            percent: Discount percentage (0-100).

        Raises:
            ValueError: If percent is not between 0 and 100.
        """
        if not 0 <= percent <= 100:
            raise ValueError("Discount must be between 0 and 100")
        self._discount_percent = percent

    def get_total(self):
        """Calculate the total after applying any discount."""
        subtotal = self.get_subtotal()
        discount = subtotal * (self._discount_percent / 100)
        return round(subtotal - discount, 2)

    def is_empty(self):
        """Return True if the cart has no items."""
        return len(self._items) == 0

    def clear(self):
        """Remove all items and reset discount."""
        self._items.clear()
        self._discount_percent = 0


class TestShoppingCartTDD(unittest.TestCase):
    """TDD tests for ShoppingCart, written cycle by cycle."""

    def setUp(self):
        """Create a fresh cart for each test."""
        self.cart = ShoppingCart()

    # --- Cycle 1: New cart should be empty ---
    def test_new_cart_is_empty(self):
        """A new cart should have no items."""
        self.assertTrue(self.cart.is_empty())
        self.assertEqual(self.cart.get_item_count(), 0)

    # --- Cycle 2: Add item to cart ---
    def test_add_item_to_cart(self):
        """Adding an item should make the cart non-empty."""
        self.cart.add_item("Apple", 1.50)
        self.assertFalse(self.cart.is_empty())
        self.assertEqual(self.cart.get_item_count(), 1)

    def test_add_item_with_quantity(self):
        """Adding item with quantity > 1 should work."""
        self.cart.add_item("Banana", 0.75, quantity=3)
        self.assertEqual(self.cart.get_total_quantity(), 3)

    def test_add_same_item_increases_quantity(self):
        """Adding the same item twice should increase quantity."""
        self.cart.add_item("Apple", 1.50, 2)
        self.cart.add_item("Apple", 1.50, 3)
        self.assertEqual(self.cart.get_total_quantity(), 5)

    # --- Cycle 3: Remove item from cart ---
    def test_remove_item_from_cart(self):
        """Removing an item should decrease item count."""
        self.cart.add_item("Apple", 1.50)
        self.cart.add_item("Banana", 0.75)
        self.cart.remove_item("Apple")
        self.assertEqual(self.cart.get_item_count(), 1)

    def test_remove_nonexistent_item_raises_error(self):
        """Removing an item not in cart should raise KeyError."""
        with self.assertRaises(KeyError):
            self.cart.remove_item("Ghost")

    # --- Cycle 4: Calculate total ---
    def test_total_of_empty_cart_is_zero(self):
        """Empty cart total should be zero."""
        self.assertEqual(self.cart.get_total(), 0)

    def test_total_with_single_item(self):
        """Total should equal price * quantity for single item."""
        self.cart.add_item("Book", 10.00, 2)
        self.assertEqual(self.cart.get_total(), 20.00)

    def test_total_with_multiple_items(self):
        """Total should be sum of all item subtotals."""
        self.cart.add_item("Book", 10.00, 2)
        self.cart.add_item("Pen", 1.50, 3)
        # 10*2 + 1.5*3 = 20 + 4.5 = 24.5
        self.assertEqual(self.cart.get_total(), 24.50)

    # --- Cycle 5: Apply discount ---
    def test_apply_discount(self):
        """Applying a 10% discount should reduce total."""
        self.cart.add_item("Book", 100.00)
        self.cart.apply_discount(10)
        self.assertEqual(self.cart.get_total(), 90.00)

    def test_apply_full_discount(self):
        """100% discount should make total zero."""
        self.cart.add_item("Book", 100.00)
        self.cart.apply_discount(100)
        self.assertEqual(self.cart.get_total(), 0.00)

    def test_invalid_discount_raises_error(self):
        """Discount outside 0-100 should raise ValueError."""
        with self.assertRaises(ValueError):
            self.cart.apply_discount(101)
        with self.assertRaises(ValueError):
            self.cart.apply_discount(-5)

    # --- Cycle 6: Quantity limits ---
    def test_quantity_exceeding_limit_raises_error(self):
        """Adding more than 99 units should raise ValueError."""
        with self.assertRaises(ValueError):
            self.cart.add_item("Widget", 5.00, 100)

    def test_cumulative_quantity_exceeding_limit_raises_error(self):
        """Cumulative additions exceeding 99 should raise ValueError."""
        self.cart.add_item("Widget", 5.00, 50)
        with self.assertRaises(ValueError):
            self.cart.add_item("Widget", 5.00, 50)

    def test_negative_price_raises_error(self):
        """Negative price should raise ValueError."""
        with self.assertRaises(ValueError):
            self.cart.add_item("Bad", -1.00)

    # --- Bonus: Clear cart ---
    def test_clear_empties_cart(self):
        """Clearing the cart should remove all items."""
        self.cart.add_item("Apple", 1.50, 5)
        self.cart.apply_discount(10)
        self.cart.clear()
        self.assertTrue(self.cart.is_empty())
        self.assertEqual(self.cart.get_total(), 0)


# =============================================================================
# SECTION 4: TESTING BEST PRACTICES
# =============================================================================
#
# 1. Test ONE thing per test function
#    -----------------------------------
#    Each test should verify a single behavior. If a test fails, you should
#    immediately know what went wrong without reading the whole test body.
#    - BAD:  test_user()  (tests creation, login, and deletion all at once)
#    - GOOD: test_user_creation_with_valid_email()
#
# 2. Use descriptive test names
#    ----------------------------
#    Test name should describe the scenario and expected outcome.
#    Pattern: test_<what>_<condition>_<expected_result>
#    Examples:
#      test_login_with_wrong_password_returns_error
#      test_transfer_exceeding_balance_raises_insufficient_funds
#      test_empty_cart_total_is_zero
#
# 3. Follow the AAA Pattern (Arrange-Act-Assert)
#    ----------------------------------------------
#    - Arrange: Set up the test data and preconditions
#    - Act: Execute the code under test (usually one line)
#    - Assert: Verify the expected outcome
#
#    This structure makes tests readable and consistent. When you see a
#    test following AAA, you can quickly understand what it does.
#
# 4. Test BEHAVIOR, not implementation
#    -----------------------------------
#    - BAD:  Checking that an internal list has 3 elements
#    - GOOD: Checking that get_count() returns 3
#    - Tests should survive internal refactoring without changes
#    - If you switch from a list to a dictionary internally, your tests
#      should still pass because they test the public interface
#
# 5. Tests must be INDEPENDENT
#    ----------------------------
#    - No test should depend on another test running first
#    - Use setUp/tearDown for shared setup
#    - Each test should create its own state
#    - Think of each test as a self-contained experiment
#
# 6. Always test EDGE CASES and BOUNDARY VALUES
#    ----------------------------------------------
#    - Empty inputs, zero, negative numbers, very large values
#    - Off-by-one boundaries: if limit is 100, test 99, 100, and 101
#    - None/null values, empty strings, whitespace-only strings
#    - First and last elements in collections
#
# 7. The Testing Pyramid
#    ----------------------
#    Imagine a pyramid with three layers:
#
#         /\         <-- Few E2E tests (slow, expensive)
#        /  \
#       /----\       <-- Some integration tests (moderate)
#      /      \
#     /--------\     <-- Many unit tests (fast, cheap)
#
#    - Unit tests (base): Test individual functions/classes in isolation.
#      These are fast, cheap, and you should have many of them.
#    - Integration tests (middle): Test how components work together.
#      E.g., does your service correctly use the database layer?
#    - End-to-end tests (top): Test the whole system from the user
#      perspective. Slow, brittle, but catch integration issues.
#
#    Analogy:
#      Quality control in a car factory:
#      - Unit tests = Testing each bolt, screw, and wire individually
#      - Integration tests = Testing the engine assembly works
#      - E2E tests = Test-driving the complete car on a track


class TestBestPracticesDemo(unittest.TestCase):
    """
    Demonstrates testing best practices through concrete examples.
    """

    # --- AAA Pattern Example ---
    def test_aaa_pattern_example(self):
        """
        Demonstrates the Arrange-Act-Assert pattern clearly.
        """
        # Arrange: set up the data
        cart = ShoppingCart()
        cart.add_item("Laptop", 999.99)

        # Act: perform the action
        total = cart.get_total()

        # Assert: verify the result
        self.assertEqual(total, 999.99)

    # --- Boundary Value Testing ---
    def test_boundary_stack_with_one_item(self):
        """Boundary: stack with exactly one item after push and pop."""
        stack = Stack()
        stack.push("only")
        result = stack.pop()
        self.assertEqual(result, "only")
        self.assertTrue(stack.is_empty())

    def test_boundary_password_exact_minimum_length(self):
        """Boundary: password at exactly the minimum length."""
        validator = PasswordValidator()
        # Exactly 8 characters, meets all criteria
        self.assertTrue(validator.is_valid("Abcde1!x"))

    def test_boundary_password_one_below_minimum(self):
        """Boundary: password one character short of minimum."""
        validator = PasswordValidator()
        valid, _ = validator.validate("Abcd1!x")  # 7 chars
        self.assertFalse(valid)

    # --- Testing behavior, not implementation ---
    def test_cart_total_behavior_not_implementation(self):
        """
        We test what the cart DOES (returns correct total),
        not HOW it does it (internal dictionary structure).
        """
        cart = ShoppingCart()
        cart.add_item("A", 10.00, 2)
        cart.add_item("B", 5.00, 1)

        # GOOD: testing behavior
        self.assertEqual(cart.get_total(), 25.00)
        self.assertEqual(cart.get_item_count(), 2)

        # BAD (don't do this): testing implementation
        # self.assertEqual(len(cart._items), 2)  # accessing private!


# =============================================================================
# SECTION 5: CODE COVERAGE
# =============================================================================
#
# What is Code Coverage?
# ----------------------
# Code coverage measures what percentage of your code is executed during
# testing. It helps identify untested code paths -- the dark corners of
# your codebase where bugs might be hiding.
#
# Types of Coverage:
# -------------------
#   - Line Coverage: What % of lines were executed?
#     Simplest metric. A line is "covered" if it ran during tests.
#
#   - Branch Coverage: What % of if/else branches were taken?
#     More thorough. Checks that both True and False paths of every
#     conditional were exercised.
#
#   - Path Coverage: What % of all possible execution paths were taken?
#     Most thorough but often impractical (combinatorial explosion).
#
# Analogy:
#   Imagine your code is a city with many streets:
#   - Line coverage = How many streets did your tests drive through?
#   - Branch coverage = At every intersection, did you go both ways?
#   - Path coverage = Did you try every possible route through the city?
#
# Why 100% Coverage != Bug-Free:
# --------------------------------
# This is a critical misconception. Consider:
#
#   def add(a, b):
#       return a * b  # BUG: should be a + b
#
#   def test_add():
#       assert add(0, 0) == 0  # PASSES! 0*0 == 0+0 == 0
#
# The test achieves 100% line coverage, but the code has a bug.
# Coverage measures execution, not correctness. You can execute every
# line without properly verifying the behavior.
#
# Using coverage.py:
# ------------------
#   # Install:
#   pip install coverage
#
#   # Run tests with coverage tracking:
#   python -m coverage run -m unittest discover
#
#   # Or with a specific test file:
#   python -m coverage run -m unittest test_my_module
#
#   # View report in terminal:
#   python -m coverage report
#
#   # Show which lines are missed:
#   python -m coverage report --show-missing
#
#   # Generate a beautiful HTML report:
#   python -m coverage html
#   # Then open htmlcov/index.html in your browser
#
#   # Combine run + report in one go:
#   python -m coverage run -m unittest discover && python -m coverage report
#
# Reading a Coverage Report:
# --------------------------
#   Name                    Stmts   Miss  Cover   Missing
#   -----------------------------------------------------
#   my_module.py               50      5    90%   23-25, 40, 45
#   my_other_module.py         30      0   100%
#   -----------------------------------------------------
#   TOTAL                      80      5    94%
#
#   This tells you:
#   - my_module.py has 50 statements, 5 were never executed (90%)
#   - Lines 23-25, 40, and 45 were not reached by any test
#   - my_other_module.py is fully covered
#   - Overall project coverage is 94%
#
# Coverage Goals:
# ---------------
#   - Aim for 80%+ as a reasonable baseline for most projects
#   - Critical code (payment processing, authentication, security)
#     should aim for 95%+ coverage
#   - Don't chase 100% blindly -- some code is not worth testing
#     (e.g., trivial getters, __repr__ methods, debug-only code)
#   - Focus on meaningful tests that verify behavior, not just
#     executing lines to inflate the coverage number
#   - Coverage is a useful metric, but it's a floor, not a ceiling


# =============================================================================
# SECTION 6: TESTING ANTI-PATTERNS
# =============================================================================
#
# Anti-Pattern 1: Testing Private Methods
# -----------------------------------------
# Private methods (prefixed with _) are implementation details. They can
# change freely as long as the public API still works. If you test them
# directly, your tests become coupled to the implementation.
#
#   BAD:
#     def test_internal_hash(self):
#         result = shortener._generate_code("http://example.com")
#         self.assertEqual(result, "abc123")
#
#   GOOD:
#     def test_shorten_produces_valid_code(self):
#         code = shortener.shorten("http://example.com")
#         self.assertTrue(len(code) > 0)
#
# If you feel a strong urge to test a private method, that is often a
# signal that the method should be extracted into its own class with
# a public interface.
#
#
# Anti-Pattern 2: Order-Dependent Tests
# ---------------------------------------
# Tests that rely on another test running first create hidden dependencies.
# If test ordering changes (which it can!), tests break mysteriously.
#
#   BAD:
#     class TestUser:
#         user = None
#         def test_a_create(self):
#             TestUser.user = create_user("alice")
#         def test_b_login(self):
#             login(TestUser.user)  # fails if test_a didn't run!
#
#   GOOD:
#     class TestUser:
#         def setUp(self):
#             self.user = create_user("alice")
#         def test_login(self):
#             login(self.user)  # each test creates its own user
#
#
# Anti-Pattern 3: External Service Dependencies
# ------------------------------------------------
# Tests that hit real databases, APIs, or file systems are slow, flaky,
# and require specific infrastructure to run.
#
#   BAD:
#     def test_get_weather(self):
#         result = fetch_weather_from_api("London")  # real HTTP call!
#         self.assertEqual(result["city"], "London")
#
#   GOOD:
#     def test_get_weather(self):
#         mock_response = {"city": "London", "temp": 15}
#         result = parse_weather(mock_response)  # test the logic only
#         self.assertEqual(result["city"], "London")
#
#
# Anti-Pattern 4: Fragile Tests
# -------------------------------
# Tests that break when you change things that should not matter.
# Common causes: testing exact error messages, testing object identity
# instead of equality, relying on dictionary ordering in older Python.
#
#   BAD:
#     self.assertEqual(str(error), "Error: invalid input at line 5 col 3")
#
#   GOOD:
#     self.assertIn("invalid input", str(error))
#
#
# Anti-Pattern 5: Slow Tests
# ----------------------------
# Unit tests should run in milliseconds. If your test suite takes minutes,
# developers will stop running it frequently.
#
# Common causes of slow tests:
#   - Real database connections
#   - Network calls
#   - time.sleep() in tests
#   - Reading/writing large files
#   - Complex setup that could be simplified
#
# Fix: Use mocks, in-memory databases, and test doubles.
#
#
# Anti-Pattern 6: Testing Trivial Code
# ---------------------------------------
# Don't waste time testing code that cannot meaningfully fail.
#
#   BAD:
#     def test_name_is_set(self):
#         user = User(name="Alice")
#         self.assertEqual(user.name, "Alice")  # testing Python itself!
#
#   Focus your testing effort on code that has:
#   - Conditional logic (if/else)
#   - Calculations
#   - State changes
#   - Error handling
#   - Complex transformations
#
#
# Anti-Pattern 7: The "Ice Cream Cone" Anti-Pattern
# ---------------------------------------------------
# The inverse of the testing pyramid:
#
#     /----------\     <-- Many E2E tests (slow, brittle!)
#      \--------/
#       \------/       <-- Some integration tests
#        \----/
#         \--/         <-- Few unit tests
#
# This results in a test suite that is:
#   - Very slow to run (minutes or hours)
#   - Extremely brittle (UI changes break everything)
#   - Hard to debug (failure could be anywhere)
#   - Expensive to maintain
#
# Fix: Invert the ratio. Write many fast unit tests, supplement with
# integration tests, and use E2E tests sparingly for critical paths.
#
# Analogy for all anti-patterns:
#   Anti-patterns in testing are like bad habits in cooking:
#   - Testing privates = Tasting raw flour instead of the baked bread
#   - Order-dependent = A recipe that only works if you cooked soup yesterday
#   - External deps = Needing a special oven that exists in only one kitchen
#   - Fragile tests = A recipe that fails if you use a different brand of salt
#   - Slow tests = A recipe that takes 12 hours for a simple sandwich
#   - Trivial tests = Testing whether water is wet
#   - Ice Cream Cone = Building the roof before the foundation


# =============================================================================
# SECTION 7: ORGANIZING A REAL TEST SUITE
# =============================================================================
#
# Project Structure:
# ------------------
# A well-organized project separates source code from tests and mirrors
# the source structure in the test directory:
#
#   my_project/
#   +-- src/
#   |   +-- __init__.py
#   |   +-- models/
#   |   |   +-- __init__.py
#   |   |   +-- user.py
#   |   |   +-- product.py
#   |   +-- services/
#   |   |   +-- __init__.py
#   |   |   +-- auth_service.py
#   |   |   +-- cart_service.py
#   |   +-- utils/
#   |       +-- __init__.py
#   |       +-- validators.py
#   +-- tests/
#   |   +-- __init__.py
#   |   +-- conftest.py               <-- shared fixtures (pytest)
#   |   +-- test_models/
#   |   |   +-- __init__.py
#   |   |   +-- test_user.py
#   |   |   +-- test_product.py
#   |   +-- test_services/
#   |   |   +-- __init__.py
#   |   |   +-- test_auth.py
#   |   |   +-- test_cart.py
#   |   +-- test_utils/
#   |       +-- __init__.py
#   |       +-- test_validators.py
#   +-- pyproject.toml
#   +-- README.md
#
# Naming Conventions:
# -------------------
#   - Test files:    test_<module_name>.py  (prefix with test_)
#   - Test classes:  Test<ClassName>        (prefix with Test)
#   - Test methods:  test_<method>_<scenario>_<expected>
#   - Fixture files: conftest.py (pytest auto-discovers these)
#
# Why Mirror the Structure?
# -------------------------
# When you see src/models/user.py, you know immediately that its tests
# live in tests/test_models/test_user.py. No guessing, no searching.
#
# conftest.py (for pytest users):
# --------------------------------
# A special file that pytest auto-discovers. It contains shared fixtures
# that are available to all tests in the same directory and below.
#
# Example conftest.py:
#   import pytest
#
#   @pytest.fixture
#   def sample_user():
#       return User(name="Alice", email="alice@example.com")
#
#   @pytest.fixture
#   def empty_cart():
#       return ShoppingCart()
#
# Any test function can then use these fixtures by name:
#   def test_user_name(sample_user):
#       assert sample_user.name == "Alice"
#
# CI/CD Integration:
# ------------------
# Continuous Integration runs your tests automatically on every push or
# pull request. This catches bugs before they reach the main branch.
#
# Example GitHub Actions workflow (.github/workflows/tests.yml):
#
#   name: Tests
#   on: [push, pull_request]
#   jobs:
#     test:
#       runs-on: ubuntu-latest
#       steps:
#         - uses: actions/checkout@v4
#         - uses: actions/setup-python@v5
#           with:
#             python-version: "3.12"
#         - run: pip install -r requirements.txt
#         - run: python -m pytest tests/ --cov=src/ --cov-report=xml
#         - run: python -m coverage report --fail-under=80
#
# Key CI/CD practices:
#   - Run tests on every push and every pull request
#   - Enforce a minimum coverage threshold (e.g., 80%)
#   - Block merging if any test fails
#   - Run linters (flake8, mypy) alongside tests
#   - Keep the CI pipeline fast (under 5 minutes ideally)


# =============================================================================
# SECTION 8: COMPLETE TDD PROJECT - URL SHORTENER
# =============================================================================
#
# Building a URL Shortener from scratch using TDD.
#
# Features:
#   1. shorten(url) -> returns a short code
#   2. resolve(code) -> returns original URL
#   3. list_urls() -> returns all URL mappings
#   4. delete(code) -> removes a URL mapping
#   5. Click counting -> tracks how many times a short URL is resolved
#
# Analogy:
#   A URL shortener is like a coat check at a restaurant. You hand in your
#   long coat (URL), get a small numbered ticket (short code), and can
#   retrieve your coat later with the ticket. The coat check also tracks
#   how many times you have retrieved your coat (click counting).


class URLShortener:
    """
    A URL shortener that maps long URLs to short codes.

    Built entirely with TDD -- every feature was test-driven.
    """

    def __init__(self, base_url="http://short.ly/"):
        """
        Initialize the URL shortener.

        Args:
            base_url: The base URL prefix for shortened URLs.
        """
        self._url_map = {}
        self._code_map = {}
        self._click_counts = {}
        self._base_url = base_url

    def shorten(self, url):
        """
        Shorten a URL and return the short code.

        If the URL has already been shortened, return the existing code.

        Args:
            url: The URL to shorten.

        Returns:
            str: The short code (not the full URL).

        Raises:
            ValueError: If the URL is empty or invalid.
        """
        if not url or not isinstance(url, str):
            raise ValueError("URL cannot be empty")

        if not url.startswith(("http://", "https://")):
            raise ValueError(
                "URL must start with http:// or https://"
            )

        if url in self._url_map:
            return self._url_map[url]

        code = self._generate_code(url)
        self._url_map[url] = code
        self._code_map[code] = url
        self._click_counts[code] = 0

        return code

    def _generate_code(self, url):
        """Generate a unique short code from the URL."""
        hash_hex = hashlib.md5(url.encode()).hexdigest()
        code = hash_hex[:6]

        # Handle hash collisions by extending the hash slice
        suffix = 6
        while code in self._code_map:
            suffix += 1
            code = hash_hex[:suffix]

        return code

    def resolve(self, code):
        """
        Resolve a short code back to the original URL.

        Also increments the click count for the code.

        Args:
            code: The short code to resolve.

        Returns:
            str: The original URL.

        Raises:
            KeyError: If the code does not exist.
        """
        if code not in self._code_map:
            raise KeyError(f"Short code '{code}' not found")

        self._click_counts[code] += 1
        return self._code_map[code]

    def get_full_short_url(self, code):
        """Return the complete shortened URL with base prefix."""
        if code not in self._code_map:
            raise KeyError(f"Short code '{code}' not found")
        return self._base_url + code

    def list_urls(self):
        """
        List all URL mappings.

        Returns:
            dict: {code: url} for all stored URLs.
        """
        return dict(self._code_map)

    def delete(self, code):
        """
        Delete a URL mapping by its short code.

        Args:
            code: The short code to delete.

        Raises:
            KeyError: If the code does not exist.
        """
        if code not in self._code_map:
            raise KeyError(f"Short code '{code}' not found")

        url = self._code_map[code]
        del self._code_map[code]
        del self._url_map[url]
        del self._click_counts[code]

    def get_click_count(self, code):
        """
        Get the number of times a short URL has been resolved.

        Args:
            code: The short code.

        Returns:
            int: Number of clicks (resolves).

        Raises:
            KeyError: If the code does not exist.
        """
        if code not in self._click_counts:
            raise KeyError(f"Short code '{code}' not found")
        return self._click_counts[code]

    def get_stats(self, code):
        """
        Get full statistics for a short code.

        Returns:
            dict with short_code, original_url, full_short_url, clicks.
        """
        if code not in self._code_map:
            raise KeyError(f"Short code '{code}' not found")

        return {
            "short_code": code,
            "original_url": self._code_map[code],
            "full_short_url": self._base_url + code,
            "clicks": self._click_counts[code],
        }

    def total_urls(self):
        """Return the total number of shortened URLs."""
        return len(self._code_map)


class TestURLShortenerTDD(unittest.TestCase):
    """
    Complete TDD test suite for URLShortener.

    15+ tests covering all features, edge cases, and error handling.
    Written in TDD order: each test was written before its implementation.
    """

    def setUp(self):
        """Create a fresh URL shortener for each test."""
        self.shortener = URLShortener()

    # --- TDD Cycle 1: Basic shortening ---
    def test_shorten_returns_a_code(self):
        """Shortening a URL should return a non-empty string code."""
        code = self.shortener.shorten("https://example.com")
        self.assertIsInstance(code, str)
        self.assertTrue(len(code) > 0)

    def test_shorten_returns_consistent_code(self):
        """Shortening the same URL twice should return the same code."""
        code1 = self.shortener.shorten("https://example.com")
        code2 = self.shortener.shorten("https://example.com")
        self.assertEqual(code1, code2)

    def test_different_urls_get_different_codes(self):
        """Different URLs should produce different short codes."""
        code1 = self.shortener.shorten("https://example.com")
        code2 = self.shortener.shorten("https://other.com")
        self.assertNotEqual(code1, code2)

    def test_short_code_is_reasonably_short(self):
        """Short code should be much shorter than the original URL."""
        url = "https://www.example.com/very/long/path/to/page"
        code = self.shortener.shorten(url)
        self.assertTrue(len(code) < len(url))

    # --- TDD Cycle 2: Resolving URLs ---
    def test_resolve_returns_original_url(self):
        """Resolving a code should return the original URL."""
        code = self.shortener.shorten("https://example.com")
        url = self.shortener.resolve(code)
        self.assertEqual(url, "https://example.com")

    def test_resolve_unknown_code_raises_error(self):
        """Resolving an unknown code should raise KeyError."""
        with self.assertRaises(KeyError):
            self.shortener.resolve("nonexistent")

    # --- TDD Cycle 3: Listing URLs ---
    def test_list_urls_empty_initially(self):
        """New shortener should have no URLs listed."""
        self.assertEqual(self.shortener.list_urls(), {})

    def test_list_urls_returns_all_mappings(self):
        """All shortened URLs should appear in the listing."""
        self.shortener.shorten("https://example.com")
        self.shortener.shorten("https://other.com")
        urls = self.shortener.list_urls()
        self.assertEqual(len(urls), 2)
        self.assertIn("https://example.com", urls.values())
        self.assertIn("https://other.com", urls.values())

    # --- TDD Cycle 4: Deleting URLs ---
    def test_delete_removes_url_mapping(self):
        """Deleting a code should remove it from the system."""
        code = self.shortener.shorten("https://example.com")
        self.shortener.delete(code)
        self.assertEqual(self.shortener.total_urls(), 0)

    def test_delete_unknown_code_raises_error(self):
        """Deleting an unknown code should raise KeyError."""
        with self.assertRaises(KeyError):
            self.shortener.delete("nonexistent")

    def test_deleted_url_cannot_be_resolved(self):
        """After deletion, the code should no longer resolve."""
        code = self.shortener.shorten("https://example.com")
        self.shortener.delete(code)
        with self.assertRaises(KeyError):
            self.shortener.resolve(code)

    # --- TDD Cycle 5: Click counting ---
    def test_new_url_has_zero_clicks(self):
        """A newly shortened URL should have zero clicks."""
        code = self.shortener.shorten("https://example.com")
        self.assertEqual(self.shortener.get_click_count(code), 0)

    def test_resolve_increments_click_count(self):
        """Each resolve should increment the click count by one."""
        code = self.shortener.shorten("https://example.com")
        self.shortener.resolve(code)
        self.shortener.resolve(code)
        self.shortener.resolve(code)
        self.assertEqual(self.shortener.get_click_count(code), 3)

    def test_click_count_unknown_code_raises_error(self):
        """Getting click count for unknown code should raise KeyError."""
        with self.assertRaises(KeyError):
            self.shortener.get_click_count("nonexistent")

    # --- TDD Cycle 6: Input validation ---
    def test_shorten_empty_url_raises_error(self):
        """Empty URL should raise ValueError."""
        with self.assertRaises(ValueError):
            self.shortener.shorten("")

    def test_shorten_none_url_raises_error(self):
        """None URL should raise ValueError."""
        with self.assertRaises(ValueError):
            self.shortener.shorten(None)

    def test_shorten_invalid_url_raises_error(self):
        """URL without http(s) prefix should raise ValueError."""
        with self.assertRaises(ValueError):
            self.shortener.shorten("not-a-url")

    # --- TDD Cycle 7: Statistics and extras ---
    def test_get_stats_returns_full_info(self):
        """Stats should include code, original URL, and clicks."""
        code = self.shortener.shorten("https://example.com")
        self.shortener.resolve(code)
        stats = self.shortener.get_stats(code)
        self.assertEqual(stats["short_code"], code)
        self.assertEqual(
            stats["original_url"], "https://example.com"
        )
        self.assertEqual(stats["clicks"], 1)
        self.assertTrue(
            stats["full_short_url"].startswith("http://short.ly/")
        )

    def test_total_urls_count(self):
        """total_urls should track the number of shortened URLs."""
        self.assertEqual(self.shortener.total_urls(), 0)
        self.shortener.shorten("https://a.com")
        self.shortener.shorten("https://b.com")
        self.assertEqual(self.shortener.total_urls(), 2)

    def test_get_full_short_url(self):
        """Full short URL should combine base URL and code."""
        code = self.shortener.shorten("https://example.com")
        full_url = self.shortener.get_full_short_url(code)
        self.assertEqual(full_url, f"http://short.ly/{code}")

    def test_get_full_short_url_unknown_raises_error(self):
        """Full URL for unknown code should raise KeyError."""
        with self.assertRaises(KeyError):
            self.shortener.get_full_short_url("bad")

    def test_reshorten_after_delete(self):
        """A deleted URL should be re-shortenable."""
        code1 = self.shortener.shorten("https://example.com")
        self.shortener.delete(code1)
        code2 = self.shortener.shorten("https://example.com")
        self.assertIsInstance(code2, str)
        self.assertTrue(len(code2) > 0)

    def test_multiple_urls_independent_click_counts(self):
        """Click counts for different URLs should be independent."""
        code_a = self.shortener.shorten("https://a.com")
        code_b = self.shortener.shorten("https://b.com")
        self.shortener.resolve(code_a)
        self.shortener.resolve(code_a)
        self.shortener.resolve(code_b)
        self.assertEqual(self.shortener.get_click_count(code_a), 2)
        self.assertEqual(self.shortener.get_click_count(code_b), 1)


# =============================================================================
# SECTION 9: EXERCISES
# =============================================================================
#
# Exercise 1: TDD - Temperature Converter
# -----------------------------------------
# Build a TemperatureConverter class using TDD with these requirements:
#   - celsius_to_fahrenheit(c): F = C * 9/5 + 32
#   - fahrenheit_to_celsius(f): C = (F - 32) * 5/9
#   - celsius_to_kelvin(c): K = C + 273.15
#   - Handle absolute zero: raise ValueError if temp below -273.15 C
# Write at least 5 tests.
#
#
# Exercise 2: TDD - Bank Account
# --------------------------------
# Build a BankAccount class using TDD with these requirements:
#   - Initialize with owner name and optional starting balance (default 0)
#   - deposit(amount): add money (must be positive)
#   - withdraw(amount): remove money (must be positive, cannot exceed balance)
#   - get_balance(): return current balance
#   - transfer(other_account, amount): move money between accounts
# Write at least 6 tests.
#
#
# Exercise 3: TDD - Todo List
# -----------------------------
# Build a TodoList class using TDD with these requirements:
#   - add_task(title): add a new task (title cannot be empty)
#   - complete_task(title): mark a task as complete
#   - get_pending(): return list of incomplete tasks
#   - get_completed(): return list of completed tasks
#   - delete_task(title): remove a task entirely
#   - Task titles must be unique (raise ValueError if duplicate)
# Write at least 6 tests.
#
#
# Exercise 4: Best Practices Review
# -----------------------------------
# Identify the anti-patterns in this pseudo-test code and explain
# how to fix each one:
#
#   class TestBadExample(unittest.TestCase):
#       shared_user = None
#
#       def test_a_create_user(self):
#           TestBadExample.shared_user = create_user("alice")
#           self.assertIsNotNone(TestBadExample.shared_user)
#
#       def test_b_login_user(self):
#           # depends on test_a running first!
#           result = login(TestBadExample.shared_user)
#           self.assertTrue(result)
#           self.assertEqual(TestBadExample.shared_user._password, "hashed")
#
#       def test_c_delete_user(self):
#           delete_user(TestBadExample.shared_user)
#           time.sleep(2)
#           self.assertIsNone(get_user("alice"))
#
#
# Exercise 5: Coverage Analysis
# ------------------------------
# Given this function:
#   def categorize(score):
#       if score < 0 or score > 100:
#           raise ValueError("Invalid score")
#       if score >= 90:
#           return "A"
#       elif score >= 80:
#           return "B"
#       elif score >= 70:
#           return "C"
#       elif score >= 60:
#           return "D"
#       else:
#           return "F"
#
# Write the minimum set of tests to achieve 100% branch coverage.


# =============================================================================
# EXERCISE SOLUTIONS
# =============================================================================


# ---- Exercise 1 Solution: Temperature Converter ----

class TemperatureConverter:
    """Temperature converter built with TDD."""

    ABSOLUTE_ZERO_C = -273.15

    def _validate_celsius(self, celsius):
        """Validate that temperature is not below absolute zero."""
        if celsius < self.ABSOLUTE_ZERO_C:
            raise ValueError(
                "Temperature cannot be below absolute zero "
                f"({self.ABSOLUTE_ZERO_C} C)"
            )

    def celsius_to_fahrenheit(self, celsius):
        """Convert Celsius to Fahrenheit: F = C * 9/5 + 32."""
        self._validate_celsius(celsius)
        return round(celsius * 9 / 5 + 32, 2)

    def fahrenheit_to_celsius(self, fahrenheit):
        """Convert Fahrenheit to Celsius: C = (F - 32) * 5/9."""
        celsius = round((fahrenheit - 32) * 5 / 9, 2)
        self._validate_celsius(celsius)
        return celsius

    def celsius_to_kelvin(self, celsius):
        """Convert Celsius to Kelvin: K = C + 273.15."""
        self._validate_celsius(celsius)
        return round(celsius + 273.15, 2)


class TestTemperatureConverterSolution(unittest.TestCase):
    """Tests for Exercise 1: Temperature Converter."""

    def setUp(self):
        self.converter = TemperatureConverter()

    def test_celsius_to_fahrenheit_boiling_point(self):
        """100 C should be 212 F (boiling point of water)."""
        self.assertEqual(
            self.converter.celsius_to_fahrenheit(100), 212.0
        )

    def test_celsius_to_fahrenheit_freezing_point(self):
        """0 C should be 32 F (freezing point of water)."""
        self.assertEqual(
            self.converter.celsius_to_fahrenheit(0), 32.0
        )

    def test_fahrenheit_to_celsius_boiling(self):
        """212 F should be 100 C."""
        self.assertEqual(
            self.converter.fahrenheit_to_celsius(212), 100.0
        )

    def test_celsius_to_kelvin_zero(self):
        """0 C should be 273.15 K."""
        self.assertEqual(
            self.converter.celsius_to_kelvin(0), 273.15
        )

    def test_absolute_zero_celsius_to_kelvin(self):
        """Absolute zero (-273.15 C) should be 0 K."""
        result = self.converter.celsius_to_kelvin(-273.15)
        self.assertEqual(result, 0.0)

    def test_below_absolute_zero_raises_error(self):
        """Temperature below absolute zero should raise ValueError."""
        with self.assertRaises(ValueError):
            self.converter.celsius_to_fahrenheit(-274)

    def test_negative_forty_crossover(self):
        """-40 C should equal -40 F (the crossover point)."""
        self.assertEqual(
            self.converter.celsius_to_fahrenheit(-40), -40.0
        )

    def test_fahrenheit_to_celsius_freezing(self):
        """32 F should be 0 C."""
        self.assertEqual(
            self.converter.fahrenheit_to_celsius(32), 0.0
        )

    def test_body_temperature(self):
        """37 C should be 98.6 F (human body temperature)."""
        self.assertEqual(
            self.converter.celsius_to_fahrenheit(37), 98.6
        )


# ---- Exercise 2 Solution: Bank Account ----

class BankAccount:
    """Bank account built with TDD."""

    def __init__(self, owner, balance=0):
        """
        Initialize a bank account.

        Args:
            owner: Account owner name.
            balance: Starting balance (default 0).

        Raises:
            ValueError: If starting balance is negative.
        """
        if balance < 0:
            raise ValueError("Starting balance cannot be negative")
        self.owner = owner
        self._balance = balance

    def get_balance(self):
        """Return the current balance."""
        return self._balance

    def deposit(self, amount):
        """
        Deposit money into the account.

        Raises:
            ValueError: If amount is not positive.
        """
        if amount <= 0:
            raise ValueError("Deposit amount must be positive")
        self._balance += amount

    def withdraw(self, amount):
        """
        Withdraw money from the account.

        Raises:
            ValueError: If amount is not positive or exceeds balance.
        """
        if amount <= 0:
            raise ValueError("Withdrawal amount must be positive")
        if amount > self._balance:
            raise ValueError("Insufficient funds")
        self._balance -= amount

    def transfer(self, other_account, amount):
        """
        Transfer money to another account.

        This is atomic: if withdraw fails, no money moves.

        Args:
            other_account: The BankAccount to transfer to.
            amount: The amount to transfer.
        """
        self.withdraw(amount)
        other_account.deposit(amount)


class TestBankAccountSolution(unittest.TestCase):
    """Tests for Exercise 2: Bank Account."""

    def setUp(self):
        self.account = BankAccount("Alice", 100)

    def test_initial_balance(self):
        """Account should start with the specified balance."""
        self.assertEqual(self.account.get_balance(), 100)

    def test_default_balance_is_zero(self):
        """Account without balance arg should start at zero."""
        acc = BankAccount("Bob")
        self.assertEqual(acc.get_balance(), 0)

    def test_deposit_increases_balance(self):
        """Depositing money should increase the balance."""
        self.account.deposit(50)
        self.assertEqual(self.account.get_balance(), 150)

    def test_deposit_zero_raises_error(self):
        """Depositing zero should raise ValueError."""
        with self.assertRaises(ValueError):
            self.account.deposit(0)

    def test_deposit_negative_raises_error(self):
        """Depositing a negative amount should raise ValueError."""
        with self.assertRaises(ValueError):
            self.account.deposit(-10)

    def test_withdraw_decreases_balance(self):
        """Withdrawing money should decrease the balance."""
        self.account.withdraw(30)
        self.assertEqual(self.account.get_balance(), 70)

    def test_withdraw_exact_balance(self):
        """Withdrawing the exact balance should leave zero."""
        self.account.withdraw(100)
        self.assertEqual(self.account.get_balance(), 0)

    def test_withdraw_exceeding_balance_raises_error(self):
        """Withdrawing more than balance should raise ValueError."""
        with self.assertRaises(ValueError):
            self.account.withdraw(200)

    def test_withdraw_zero_raises_error(self):
        """Withdrawing zero should raise ValueError."""
        with self.assertRaises(ValueError):
            self.account.withdraw(0)

    def test_transfer_moves_money_between_accounts(self):
        """Transfer should deduct from sender and add to receiver."""
        bob = BankAccount("Bob", 50)
        self.account.transfer(bob, 40)
        self.assertEqual(self.account.get_balance(), 60)
        self.assertEqual(bob.get_balance(), 90)

    def test_transfer_insufficient_funds_raises_error(self):
        """Transfer exceeding balance should raise ValueError."""
        bob = BankAccount("Bob")
        with self.assertRaises(ValueError):
            self.account.transfer(bob, 200)

    def test_negative_starting_balance_raises_error(self):
        """Creating account with negative balance should fail."""
        with self.assertRaises(ValueError):
            BankAccount("Eve", -50)

    def test_owner_name_stored(self):
        """Account should store the owner name."""
        self.assertEqual(self.account.owner, "Alice")


# ---- Exercise 3 Solution: Todo List ----

class TodoList:
    """A simple todo list built with TDD."""

    def __init__(self):
        """Initialize an empty todo list."""
        self._tasks = {}

    def add_task(self, title):
        """
        Add a new task to the list.

        Args:
            title: The task title (must be non-empty and unique).

        Raises:
            ValueError: If title is empty or already exists.
        """
        if not title or not title.strip():
            raise ValueError("Task title cannot be empty")
        if title in self._tasks:
            raise ValueError(f"Task '{title}' already exists")
        self._tasks[title] = False  # False = not completed

    def complete_task(self, title):
        """
        Mark a task as completed.

        Raises:
            KeyError: If the task does not exist.
        """
        if title not in self._tasks:
            raise KeyError(f"Task '{title}' not found")
        self._tasks[title] = True

    def get_pending(self):
        """Return a list of incomplete task titles."""
        return [
            title for title, done in self._tasks.items()
            if not done
        ]

    def get_completed(self):
        """Return a list of completed task titles."""
        return [
            title for title, done in self._tasks.items()
            if done
        ]

    def delete_task(self, title):
        """
        Delete a task from the list entirely.

        Raises:
            KeyError: If the task does not exist.
        """
        if title not in self._tasks:
            raise KeyError(f"Task '{title}' not found")
        del self._tasks[title]

    def total_tasks(self):
        """Return the total number of tasks."""
        return len(self._tasks)


class TestTodoListSolution(unittest.TestCase):
    """Tests for Exercise 3: Todo List."""

    def setUp(self):
        self.todo = TodoList()

    def test_new_list_is_empty(self):
        """A new todo list should have no tasks."""
        self.assertEqual(self.todo.get_pending(), [])
        self.assertEqual(self.todo.get_completed(), [])

    def test_add_task_appears_in_pending(self):
        """Adding a task should make it appear in pending list."""
        self.todo.add_task("Buy groceries")
        self.assertIn("Buy groceries", self.todo.get_pending())

    def test_add_empty_task_raises_error(self):
        """Empty task title should raise ValueError."""
        with self.assertRaises(ValueError):
            self.todo.add_task("")

    def test_add_whitespace_task_raises_error(self):
        """Whitespace-only task title should raise ValueError."""
        with self.assertRaises(ValueError):
            self.todo.add_task("   ")

    def test_add_duplicate_task_raises_error(self):
        """Adding a duplicate task title should raise ValueError."""
        self.todo.add_task("Clean house")
        with self.assertRaises(ValueError):
            self.todo.add_task("Clean house")

    def test_complete_task_moves_to_completed(self):
        """Completing a task should move it from pending to completed."""
        self.todo.add_task("Read book")
        self.todo.complete_task("Read book")
        self.assertNotIn("Read book", self.todo.get_pending())
        self.assertIn("Read book", self.todo.get_completed())

    def test_complete_nonexistent_task_raises_error(self):
        """Completing a task that does not exist should raise KeyError."""
        with self.assertRaises(KeyError):
            self.todo.complete_task("Ghost task")

    def test_delete_task_removes_it_completely(self):
        """Deleting a task should remove it from all lists."""
        self.todo.add_task("Workout")
        self.todo.delete_task("Workout")
        self.assertNotIn("Workout", self.todo.get_pending())
        self.assertNotIn("Workout", self.todo.get_completed())
        self.assertEqual(self.todo.total_tasks(), 0)

    def test_delete_nonexistent_task_raises_error(self):
        """Deleting a task that does not exist should raise KeyError."""
        with self.assertRaises(KeyError):
            self.todo.delete_task("Nope")

    def test_pending_and_completed_are_separate(self):
        """Pending and completed lists should not overlap."""
        self.todo.add_task("Task A")
        self.todo.add_task("Task B")
        self.todo.add_task("Task C")
        self.todo.complete_task("Task A")
        self.assertEqual(len(self.todo.get_pending()), 2)
        self.assertEqual(len(self.todo.get_completed()), 1)
        self.assertIn("Task B", self.todo.get_pending())
        self.assertIn("Task C", self.todo.get_pending())
        self.assertIn("Task A", self.todo.get_completed())

    def test_delete_completed_task(self):
        """A completed task can also be deleted."""
        self.todo.add_task("Done task")
        self.todo.complete_task("Done task")
        self.todo.delete_task("Done task")
        self.assertEqual(self.todo.total_tasks(), 0)

    def test_total_tasks_count(self):
        """total_tasks should reflect all tasks regardless of status."""
        self.todo.add_task("A")
        self.todo.add_task("B")
        self.todo.complete_task("A")
        self.assertEqual(self.todo.total_tasks(), 2)


# ---- Exercise 4 Solution: Best Practices Review ----
#
# Anti-patterns identified in the pseudo-code:
#
# 1. ORDER-DEPENDENT TESTS
#    Problem: test_b and test_c rely on test_a creating the user first.
#    Fix: Each test should use setUp() to create its own user instance.
#
# 2. SHARED MUTABLE STATE (class variable)
#    Problem: shared_user is modified across tests via class variable.
#    Fix: Use instance variables set in setUp(), not class variables.
#
# 3. TESTING PRIVATE ATTRIBUTES
#    Problem: test_b accesses _password (a private implementation detail).
#    Fix: Test through the public API -- e.g., verify login returns True.
#
# 4. SLOW TEST (time.sleep)
#    Problem: test_c has a 2-second sleep, making the suite slow.
#    Fix: Mock the async operation or restructure so no sleep is needed.
#
# 5. TESTS NAMED FOR ORDERING (test_a_, test_b_, test_c_)
#    Problem: Names hint at required execution order.
#    Fix: Use descriptive names: test_create_user_returns_user_object,
#    test_login_valid_user_succeeds, test_delete_user_removes_from_system.
#
# Corrected version (conceptual):
#
#   class TestUserCorrected(unittest.TestCase):
#       def setUp(self):
#           self.user = create_user("alice")
#
#       def test_create_user_returns_valid_object(self):
#           user = create_user("bob")
#           self.assertIsNotNone(user)
#
#       def test_login_with_valid_user_succeeds(self):
#           result = login(self.user)
#           self.assertTrue(result)
#
#       def test_delete_user_removes_from_system(self):
#           delete_user(self.user)
#           self.assertIsNone(get_user("alice"))


# ---- Exercise 5 Solution: Coverage Analysis ----

def categorize(score):
    """
    Categorize a numeric score into a letter grade.

    Args:
        score: An integer or float between 0 and 100 inclusive.

    Returns:
        str: The letter grade (A, B, C, D, or F).

    Raises:
        ValueError: If score is not between 0 and 100.
    """
    if score < 0 or score > 100:
        raise ValueError("Invalid score")
    if score >= 90:
        return "A"
    elif score >= 80:
        return "B"
    elif score >= 70:
        return "C"
    elif score >= 60:
        return "D"
    else:
        return "F"


class TestCategorizeSolution(unittest.TestCase):
    """
    Tests for Exercise 5: 100% branch coverage of categorize().

    Branches to cover:
      1. score < 0         -> ValueError
      2. score > 100       -> ValueError
      3. score >= 90       -> "A"
      4. 80 <= score < 90  -> "B"
      5. 70 <= score < 80  -> "C"
      6. 60 <= score < 70  -> "D"
      7. score < 60        -> "F"

    Each test hits exactly one branch. Together they achieve 100%
    branch coverage for the categorize function.
    """

    def test_negative_score_raises_error(self):
        """Branch: score < 0 triggers ValueError."""
        with self.assertRaises(ValueError):
            categorize(-1)

    def test_score_above_100_raises_error(self):
        """Branch: score > 100 triggers ValueError."""
        with self.assertRaises(ValueError):
            categorize(101)

    def test_score_95_returns_a(self):
        """Branch: score >= 90 returns A."""
        self.assertEqual(categorize(95), "A")

    def test_score_85_returns_b(self):
        """Branch: 80 <= score < 90 returns B."""
        self.assertEqual(categorize(85), "B")

    def test_score_75_returns_c(self):
        """Branch: 70 <= score < 80 returns C."""
        self.assertEqual(categorize(75), "C")

    def test_score_65_returns_d(self):
        """Branch: 60 <= score < 70 returns D."""
        self.assertEqual(categorize(65), "D")

    def test_score_50_returns_f(self):
        """Branch: score < 60 returns F."""
        self.assertEqual(categorize(50), "F")

    # --- Boundary value tests (extra thoroughness) ---
    def test_boundary_zero_returns_f(self):
        """Boundary: score = 0 (lowest valid score)."""
        self.assertEqual(categorize(0), "F")

    def test_boundary_100_returns_a(self):
        """Boundary: score = 100 (highest valid score)."""
        self.assertEqual(categorize(100), "A")

    def test_boundary_90_returns_a(self):
        """Boundary: score = 90 (exact cutoff for A)."""
        self.assertEqual(categorize(90), "A")

    def test_boundary_89_returns_b(self):
        """Boundary: score = 89 (one below A cutoff)."""
        self.assertEqual(categorize(89), "B")

    def test_boundary_80_returns_b(self):
        """Boundary: score = 80 (exact cutoff for B)."""
        self.assertEqual(categorize(80), "B")

    def test_boundary_79_returns_c(self):
        """Boundary: score = 79 (one below B cutoff)."""
        self.assertEqual(categorize(79), "C")

    def test_boundary_70_returns_c(self):
        """Boundary: score = 70 (exact cutoff for C)."""
        self.assertEqual(categorize(70), "C")

    def test_boundary_69_returns_d(self):
        """Boundary: score = 69 (one below C cutoff)."""
        self.assertEqual(categorize(69), "D")

    def test_boundary_60_returns_d(self):
        """Boundary: score = 60 (exact cutoff for D)."""
        self.assertEqual(categorize(60), "D")

    def test_boundary_59_returns_f(self):
        """Boundary: score = 59 (one below D cutoff)."""
        self.assertEqual(categorize(59), "F")


# =============================================================================
# SUMMARY
# =============================================================================
#
# What we covered in this module:
#
# 1. TDD Deep Dive
#    - The Red-Green-Refactor cycle explained with a Stack example
#    - The Three Laws of TDD (Robert C. Martin)
#    - Why TDD leads to better, more intentional design
#
# 2. Password Validator (TDD)
#    - Each requirement became one TDD cycle
#    - TDD naturally produces clean, modular, testable code
#
# 3. Shopping Cart (TDD)
#    - More complex OOP example driven entirely by tests
#    - Validation, edge cases, quantity limits, and discounts
#
# 4. Testing Best Practices
#    - AAA pattern (Arrange-Act-Assert)
#    - Descriptive names, test one thing per test
#    - Test behavior not implementation
#    - Independent tests, edge cases, boundary values
#    - The testing pyramid (many unit, some integration, few E2E)
#
# 5. Code Coverage
#    - Line, branch, and path coverage explained
#    - Using coverage.py (run, report, html)
#    - Why 100% coverage does not guarantee bug-free code
#    - Aim for 80%+ with focus on meaningful tests
#
# 6. Testing Anti-Patterns
#    - Testing private methods
#    - Order-dependent tests
#    - External service dependencies
#    - Fragile tests that break on harmless changes
#    - Slow tests that discourage running the suite
#    - Testing trivial code (waste of effort)
#    - The "Ice Cream Cone" (inverted pyramid)
#
# 7. Organizing a Real Test Suite
#    - Project structure with src/ and tests/ mirroring
#    - Naming conventions for files, classes, and methods
#    - conftest.py for shared pytest fixtures
#    - CI/CD integration with GitHub Actions
#
# 8. URL Shortener (Complete TDD Project)
#    - 22+ tests covering shorten, resolve, delete, click counting
#    - Full TDD from scratch with validation and statistics
#
# 9. Exercises with Solutions
#    - Temperature Converter, Bank Account, Todo List (TDD)
#    - Anti-pattern identification and correction
#    - Coverage analysis with boundary value testing
#
# Key Takeaways:
# ---------------
# - Always write the test FIRST, then the minimum code to pass it
# - Keep tests small, focused, and completely independent
# - Test behavior (what it does), not implementation (how it does it)
# - Aim for 80%+ coverage, but prioritize meaningful tests over numbers
# - Follow the testing pyramid: many fast unit tests at the base
# - Avoid common anti-patterns that make tests fragile or slow
# - A well-organized test suite is as important as well-organized code
# - TDD is not just about testing -- it is a design methodology
#
# Next Steps:
# -----------
# - Practice TDD on your next feature (even a small one)
# - Install coverage.py and measure your project's coverage
# - Set up CI/CD to run tests automatically on every push
# - Read: "Test-Driven Development by Example" by Kent Beck
# - Read: "Clean Code" by Robert C. Martin (Chapter 9: Unit Tests)
# =============================================================================


if __name__ == '__main__':
    unittest.main(verbosity=2)
