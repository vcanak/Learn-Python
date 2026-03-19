"""
=============================================================
  TOPIC 16 — OOP BEST PRACTICES & REAL-WORLD APPLICATION
=============================================================
Covers:
  1. Code Smells and Refactoring
  2. Naming Conventions
  3. When to Use OOP vs Functional vs Procedural
  4. Testing OOP Code
  5. Documentation (Docstrings, Type Hints)
  6. Complete Project: Library Management System

This is the capstone module. We combine EVERYTHING from the
entire OOP course into practical wisdom and a full project.
"""

import unittest
import io  # noqa: F401
import sys
from abc import ABC, abstractmethod
from dataclasses import dataclass, field  # noqa: F401
from datetime import datetime, timedelta
from typing import List, Dict, Optional, Callable, Any  # noqa: F401
from enum import Enum, auto


# =============================================================
# 1 - CODE SMELLS AND REFACTORING
# =============================================================
# "Code smell" = a surface-level indicator that something in
# the design might be wrong. It's not a bug — the code WORKS.
# But it will be hard to maintain, extend, or understand.
#
# Think of it like a messy kitchen: you CAN cook in it, but
# you'll trip over things and waste time finding utensils.
# Refactoring = cleaning the kitchen without changing the menu.

print("=" * 60)
print("CODE SMELLS AND REFACTORING")
print("=" * 60)


# --- Smell 1: God Class ---
# A class that does EVERYTHING. It knows too much, does too
# much, and is impossible to test or extend.

# BAD: God Class -- one class handles users, orders, AND emails
print("\n--- Smell: God Class ---")


class GodClassBAD:
    """BAD: This class handles users, orders, payments, AND
    email notifications. It will grow forever and become
    impossible to maintain."""

    def __init__(self):
        self.users = []
        self.orders = []

    def create_user(self, name, email):
        self.users.append({"name": name, "email": email})

    def create_order(self, user, product, amount):
        self.orders.append({
            "user": user, "product": product, "amount": amount,
        })

    def process_payment(self, order_id, method):
        pass  # payment logic mixed in

    def send_email(self, to, subject, body):
        pass  # email logic mixed in

    def generate_report(self):
        pass  # reporting logic mixed in


# GOOD: Split into focused, single-responsibility classes

class UserService:
    """Handles ONLY user-related operations."""

    def __init__(self):
        self._users: List[dict] = []

    def create_user(self, name: str, email: str) -> dict:
        user = {"name": name, "email": email}
        self._users.append(user)
        return user

    def find_user(self, name: str) -> Optional[dict]:
        for user in self._users:
            if user["name"] == name:
                return user
        return None


class OrderService:
    """Handles ONLY order-related operations."""

    def __init__(self):
        self._orders: List[dict] = []

    def create_order(
        self, user: dict, product: str, amount: float
    ) -> dict:
        order = {
            "user": user, "product": product, "amount": amount,
        }
        self._orders.append(order)
        return order


class EmailService:
    """Handles ONLY email sending."""

    def send(self, to: str, subject: str, body: str) -> str:
        return f"Email sent to {to}: {subject}"


# Now each class has ONE reason to change. UserService changes
# only when user logic changes. EmailService changes only when
# email logic changes. They can be tested independently.

user_svc = UserService()
order_svc = OrderService()
email_svc = EmailService()

alice = user_svc.create_user("Alice", "alice@mail.com")
order = order_svc.create_order(alice, "Python Book", 39.99)
print(f"  User: {alice}")
print(f"  Order: {order}")
print(f"  {email_svc.send('alice@mail.com', 'Order confirmed', '...')}")


# --- Smell 2: Long Method ---
# A method that does too many things. Hard to understand,
# test, and reuse parts of it.

print("\n--- Smell: Long Method ---")


# BAD: One long method that does everything
class ReportGeneratorBAD:
    def generate(self, sales_data):
        # Validate
        if not sales_data:
            return "No data"
        # Calculate totals
        total = sum(s["amount"] for s in sales_data)
        avg = total / len(sales_data)
        # Find best seller
        best = max(sales_data, key=lambda s: s["amount"])
        # Format report
        report = f"Total: ${total:.2f}, Avg: ${avg:.2f}"
        report += f", Best: {best['product']}"
        return report


# GOOD: Break into small, focused methods
class ReportGeneratorGOOD:
    """Each step is its own method — easy to test, easy to read."""

    def generate(self, sales_data: list) -> str:
        if not self._validate(sales_data):
            return "No data"
        total = self._calculate_total(sales_data)
        avg = self._calculate_average(sales_data)
        best = self._find_best_seller(sales_data)
        return self._format_report(total, avg, best)

    def _validate(self, data: list) -> bool:
        return bool(data)

    def _calculate_total(self, data: list) -> float:
        return sum(s["amount"] for s in data)

    def _calculate_average(self, data: list) -> float:
        return self._calculate_total(data) / len(data)

    def _find_best_seller(self, data: list) -> dict:
        return max(data, key=lambda s: s["amount"])

    def _format_report(
        self, total: float, avg: float, best: dict
    ) -> str:
        return (
            f"Total: ${total:.2f}, Avg: ${avg:.2f}, "
            f"Best: {best['product']}"
        )


sales = [
    {"product": "Widget", "amount": 100},
    {"product": "Gadget", "amount": 250},
    {"product": "Doohickey", "amount": 75},
]
report_gen = ReportGeneratorGOOD()
print(f"  Report: {report_gen.generate(sales)}")


# --- Smell 3: Feature Envy ---
# A method that uses another class's data MORE than its own.
# Sign that the method probably belongs in the other class.

print("\n--- Smell: Feature Envy ---")


# BAD: OrderPrinter reaches deep into Order's internals
class OrderForEnvy:
    def __init__(self, items, tax_rate, discount):
        self.items = items
        self.tax_rate = tax_rate
        self.discount = discount


class OrderPrinterBAD:
    """BAD: This printer knows TOO MUCH about Order's internals.
    It calculates subtotal, tax, and discount — that's Order's
    job, not the printer's."""

    def print_receipt(self, order):
        subtotal = sum(i["price"] for i in order.items)
        tax = subtotal * order.tax_rate
        total = subtotal + tax - order.discount
        return f"Subtotal: ${subtotal}, Tax: ${tax}, Total: ${total}"


# GOOD: Move calculations INTO Order where they belong
class OrderRefactored:
    def __init__(self, items, tax_rate, discount):
        self.items = items
        self.tax_rate = tax_rate
        self.discount = discount

    @property
    def subtotal(self) -> float:
        return sum(i["price"] for i in self.items)

    @property
    def tax(self) -> float:
        return self.subtotal * self.tax_rate

    @property
    def total(self) -> float:
        return self.subtotal + self.tax - self.discount


class OrderPrinterGOOD:
    """GOOD: Printer just formats — Order calculates."""

    def print_receipt(self, order: OrderRefactored) -> str:
        return (
            f"Subtotal: ${order.subtotal:.2f}, "
            f"Tax: ${order.tax:.2f}, "
            f"Total: ${order.total:.2f}"
        )


order = OrderRefactored(
    [{"price": 10}, {"price": 20}], tax_rate=0.1, discount=5
)
printer = OrderPrinterGOOD()
print(f"  {printer.print_receipt(order)}")


# --- Smell 4: Data Clumps ---
# Groups of data that always travel together. They should be
# their own class.

print("\n--- Smell: Data Clumps ---")


# BAD: passing x, y, z separately everywhere
def distance_bad(x1, y1, z1, x2, y2, z2):
    return ((x2 - x1)**2 + (y2 - y1)**2 + (z2 - z1)**2) ** 0.5


# GOOD: create a Point3D class
@dataclass
class Point3D:
    x: float
    y: float
    z: float

    def distance_to(self, other: "Point3D") -> float:
        return (
            (self.x - other.x)**2
            + (self.y - other.y)**2
            + (self.z - other.z)**2
        ) ** 0.5


p1 = Point3D(1, 2, 3)
p2 = Point3D(4, 5, 6)
print(f"  Point3D distance: {p1.distance_to(p2):.2f}")


# --- Smell 5: Primitive Obsession ---
# Using primitive types (str, int) when a small class would
# be more expressive and safer.

print("\n--- Smell: Primitive Obsession ---")


# BAD: email is just a string — no validation
def create_user_bad(name: str, email: str):
    # Who validates the email? Everyone who calls this?
    pass


# GOOD: Email is its own type with built-in validation
class Email:
    """A validated email address. Once created, it's guaranteed
    to be valid (at least has @ and a domain)."""

    def __init__(self, address: str):
        if "@" not in address or "." not in address.split("@")[-1]:
            raise ValueError(f"Invalid email: {address}")
        self._address = address.lower().strip()

    @property
    def address(self) -> str:
        return self._address

    @property
    def domain(self) -> str:
        return self._address.split("@")[1]

    def __str__(self) -> str:
        return self._address

    def __eq__(self, other) -> bool:
        if isinstance(other, Email):
            return self._address == other._address
        return False

    def __hash__(self) -> int:
        return hash(self._address)


email = Email("Alice@Example.COM")
print(f"  Email: {email}")
print(f"  Domain: {email.domain}")

try:
    bad_email = Email("not-an-email")
except ValueError as e:
    print(f"  Validation caught: {e}")


# =============================================================
# 2 - NAMING CONVENTIONS
# =============================================================
# Good naming is the cheapest form of documentation.
# Python has strong conventions (PEP 8) that everyone follows.

print("\n" + "=" * 60)
print("NAMING CONVENTIONS")
print("=" * 60)


# --- Classes: PascalCase (also called CamelCase) ---
# Each word starts with uppercase. No underscores.

class UserAccount:           # GOOD
    pass


class ShoppingCartItem:      # GOOD
    pass


# class user_account:        # BAD — looks like a function
# class useraccount:         # BAD — hard to read


# --- Methods and Functions: snake_case ---
# All lowercase, words separated by underscores.

class DemoNaming:
    def calculate_total(self):     # GOOD
        pass

    def get_user_by_id(self):      # GOOD
        pass

    # def calculateTotal(self):    # BAD — Java style, not Pythonic
    # def GetUserById(self):       # BAD — looks like a class


# --- Constants: UPPER_SNAKE_CASE ---
MAX_RETRIES = 3
DEFAULT_TIMEOUT = 30
DATABASE_URL = "postgresql://localhost/mydb"
PI = 3.14159265358979


# --- Private/Protected attributes ---
class NamingDemo:
    def __init__(self):
        self.public_attr = "anyone can access"         # Public
        self._protected_attr = "internal use"          # Protected
        self.__private_attr = "name-mangled"            # Private

    def public_method(self):
        """Anyone can call this."""
        pass

    def _internal_method(self):
        """Convention: 'internal use only'. Other code CAN call
        it, but SHOULD NOT. It's a polite 'keep out' sign."""
        pass

    def __private_method(self):
        """Name-mangled to _NamingDemo__private_method.
        Very hard to call from outside — true privacy."""
        pass


# --- Dunder (double-underscore) methods ---
# __init__, __str__, __repr__, __len__, __eq__, etc.
# These are PYTHON'S methods — never invent your own dunders.
# __init__  -> called when creating an object
# __str__   -> called by str() and print()
# __repr__  -> called by repr() in the REPL
# __len__   -> called by len()
# __eq__    -> called by == operator


# --- Meaningful Names ---
print("""
  NAMING DO'S AND DON'TS:

  BAD                      GOOD
  ----                     ----
  UA                       UserAuthentication
  calc                     calculate_total
  d                        distance
  lst                      users
  do_stuff()               send_notification()
  data                     employee_records
  tmp                      sorted_scores
  process()                validate_and_save_order()
  mgr                      connection_manager
  x, y (unless math)       width, height

  The name should tell you WHAT it is and WHY it exists.
  If you need a comment to explain a variable name, the
  name is too vague.
""")


# =============================================================
# 3 - WHEN TO USE OOP vs FUNCTIONAL vs PROCEDURAL
# =============================================================
# Python is MULTI-PARADIGM. You don't have to pick just one.
# The best Python code MIXES paradigms based on the situation.

print("=" * 60)
print("OOP vs FUNCTIONAL vs PROCEDURAL")
print("=" * 60)


# --- Same problem, three styles ---
# Problem: process a list of sales, apply discount, calculate total

# PROCEDURAL: step-by-step instructions, no classes
print("\n--- Procedural Style ---")

sales_data = [
    {"product": "Laptop", "price": 1000, "quantity": 2},
    {"product": "Mouse", "price": 25, "quantity": 5},
    {"product": "Keyboard", "price": 75, "quantity": 3},
]
DISCOUNT_RATE = 0.1


def calculate_total_procedural(sales, discount):
    """Procedural: just a function that takes data and returns
    a result. No state, no objects."""
    total = 0
    for sale in sales:
        subtotal = sale["price"] * sale["quantity"]
        discounted = subtotal * (1 - discount)
        total += discounted
    return total


result = calculate_total_procedural(sales_data, DISCOUNT_RATE)
print(f"  Procedural total: ${result:.2f}")


# FUNCTIONAL: pure functions, no mutation, use map/filter/reduce
print("\n--- Functional Style ---")


def sale_subtotal(sale: dict) -> float:
    """Pure function: same input always gives same output."""
    return sale["price"] * sale["quantity"]


def apply_discount(amount: float, rate: float) -> float:
    """Pure function: no side effects."""
    return amount * (1 - rate)


def calculate_total_functional(sales, discount):
    subtotals = map(sale_subtotal, sales)
    discounted = map(lambda s: apply_discount(s, discount), subtotals)
    return sum(discounted)


result = calculate_total_functional(sales_data, DISCOUNT_RATE)
print(f"  Functional total: ${result:.2f}")


# OOP: model the domain with objects
print("\n--- OOP Style ---")


class SaleItem:
    def __init__(self, product: str, price: float, quantity: int):
        self.product = product
        self.price = price
        self.quantity = quantity

    @property
    def subtotal(self) -> float:
        return self.price * self.quantity


class SalesReport:
    def __init__(self, discount_rate: float = 0.0):
        self._items: List[SaleItem] = []
        self._discount_rate = discount_rate

    def add_item(self, item: SaleItem) -> None:
        self._items.append(item)

    @property
    def total(self) -> float:
        raw = sum(item.subtotal for item in self._items)
        return raw * (1 - self._discount_rate)


report = SalesReport(discount_rate=0.1)
for s in sales_data:
    report.add_item(SaleItem(s["product"], s["price"], s["quantity"]))
print(f"  OOP total: ${report.total:.2f}")


# --- When to use which? ---
print("""
  WHEN TO USE EACH PARADIGM:

  PROCEDURAL (simple scripts):
    - Small scripts with linear flow
    - One-off data processing
    - No complex state management
    - Example: a script that renames files

  FUNCTIONAL (data transformations):
    - Transforming data pipelines (map, filter, reduce)
    - Pure calculations with no side effects
    - Concurrency (pure functions are thread-safe)
    - Example: processing a CSV into statistics

  OOP (modeling entities):
    - Real-world entities with state AND behavior
    - Complex systems with many interacting parts
    - GUI applications, games, web frameworks
    - When you need polymorphism and encapsulation
    - Example: a web application with users, orders, products

  HYBRID (most real Python code):
    - Use classes for your domain model
    - Use functional style for data transformations
    - Use procedural style for simple glue code
    - Example: Django (OOP models, functional views)
""")


# =============================================================
# 4 - TESTING OOP CODE
# =============================================================
# If you don't test it, how do you know it works?
# Testing is not optional — it's a professional requirement.

print("=" * 60)
print("TESTING OOP CODE")
print("=" * 60)


# --- Class to test: BankAccount ---

class InsufficientFundsError(Exception):
    """Raised when trying to withdraw more than the balance."""
    pass


class BankAccount:
    """A simple bank account with deposit, withdraw, and
    transfer capabilities."""

    def __init__(self, owner: str, balance: float = 0.0):
        self.owner = owner
        self._balance = balance

    @property
    def balance(self) -> float:
        return self._balance

    def deposit(self, amount: float) -> float:
        """Deposit money. Returns new balance."""
        if amount <= 0:
            raise ValueError("Deposit amount must be positive.")
        self._balance += amount
        return self._balance

    def withdraw(self, amount: float) -> float:
        """Withdraw money. Returns new balance."""
        if amount <= 0:
            raise ValueError("Withdrawal amount must be positive.")
        if amount > self._balance:
            raise InsufficientFundsError(
                f"Cannot withdraw ${amount:.2f}. "
                f"Balance: ${self._balance:.2f}"
            )
        self._balance -= amount
        return self._balance

    def transfer(self, other: "BankAccount", amount: float) -> None:
        """Transfer money to another account."""
        self.withdraw(amount)
        other.deposit(amount)

    def __repr__(self) -> str:
        return (
            f"BankAccount(owner='{self.owner}', "
            f"balance={self._balance:.2f})"
        )


# --- Unit Tests ---

class TestBankAccount(unittest.TestCase):
    """Test suite for BankAccount class.

    KEY CONCEPTS:
    - setUp(): runs BEFORE each test method (fresh state)
    - test_xxx(): any method starting with 'test_' is a test
    - self.assertEqual(): check two values are equal
    - self.assertRaises(): check that an exception is raised
    """

    def setUp(self):
        """Create fresh accounts before each test."""
        self.alice = BankAccount("Alice", 1000.0)
        self.bob = BankAccount("Bob", 500.0)

    def test_initial_balance(self):
        """Test that initial balance is set correctly."""
        self.assertEqual(self.alice.balance, 1000.0)
        self.assertEqual(self.bob.balance, 500.0)

    def test_deposit(self):
        """Test depositing money increases balance."""
        new_balance = self.alice.deposit(500)
        self.assertEqual(new_balance, 1500.0)
        self.assertEqual(self.alice.balance, 1500.0)

    def test_deposit_negative_raises(self):
        """Test that depositing a negative amount raises error."""
        with self.assertRaises(ValueError):
            self.alice.deposit(-100)

    def test_withdraw(self):
        """Test withdrawing money decreases balance."""
        new_balance = self.alice.withdraw(300)
        self.assertEqual(new_balance, 700.0)

    def test_withdraw_insufficient_funds(self):
        """Test that overdraft raises InsufficientFundsError."""
        with self.assertRaises(InsufficientFundsError):
            self.alice.withdraw(2000)

    def test_withdraw_negative_raises(self):
        """Test that withdrawing negative amount raises error."""
        with self.assertRaises(ValueError):
            self.alice.withdraw(-50)

    def test_transfer(self):
        """Test transferring money between accounts."""
        self.alice.transfer(self.bob, 200)
        self.assertEqual(self.alice.balance, 800.0)
        self.assertEqual(self.bob.balance, 700.0)

    def test_transfer_insufficient_funds(self):
        """Test that transferring more than balance raises error."""
        with self.assertRaises(InsufficientFundsError):
            self.bob.transfer(self.alice, 1000)

    def test_default_balance(self):
        """Test that default balance is 0."""
        account = BankAccount("Charlie")
        self.assertEqual(account.balance, 0.0)


# Run the tests programmatically (so the file runs without error):
print("\n--- Running BankAccount Tests ---")
suite = unittest.TestLoader().loadTestsFromTestCase(TestBankAccount)
runner = unittest.TextTestRunner(verbosity=2, stream=sys.stdout)
runner.run(suite)

# --- TDD Brief Intro ---
print("""
  TEST-DRIVEN DEVELOPMENT (TDD) in 30 seconds:

  1. RED:   Write a test for a feature that doesn't exist yet.
            Run it — it FAILS (red).
  2. GREEN: Write the MINIMUM code to make the test pass.
            Run it — it PASSES (green).
  3. REFACTOR: Clean up the code, keeping tests green.

  Repeat for each feature. This ensures:
    - Every feature has a test
    - You only write code you need
    - Refactoring is safe (tests catch regressions)
""")


# =============================================================
# 5 - DOCUMENTATION
# =============================================================
# Code is read far more often than it is written. Good docs
# save hours of head-scratching.

print("=" * 60)
print("DOCUMENTATION")
print("=" * 60)


class Temperature:
    """Represents a temperature with conversion capabilities.

    This class stores temperature internally in Celsius and
    provides conversion to/from Fahrenheit and Kelvin.

    Attributes:
        celsius: The temperature in degrees Celsius.

    Example:
        >>> temp = Temperature(100)
        >>> temp.fahrenheit
        212.0
        >>> temp.kelvin
        373.15
    """

    def __init__(self, celsius: float) -> None:
        """Initialize with a temperature in Celsius.

        Args:
            celsius: Temperature in degrees Celsius.

        Raises:
            ValueError: If temperature is below absolute zero.
        """
        if celsius < -273.15:
            raise ValueError(
                f"Temperature {celsius}°C is below absolute zero."
            )
        self._celsius = celsius

    @property
    def celsius(self) -> float:
        """Get temperature in Celsius."""
        return self._celsius

    @property
    def fahrenheit(self) -> float:
        """Get temperature in Fahrenheit.

        Formula: F = C * 9/5 + 32
        """
        return self._celsius * 9 / 5 + 32

    @property
    def kelvin(self) -> float:
        """Get temperature in Kelvin.

        Formula: K = C + 273.15
        """
        return self._celsius + 273.15

    @classmethod
    def from_fahrenheit(cls, fahrenheit: float) -> "Temperature":
        """Create a Temperature from Fahrenheit.

        Args:
            fahrenheit: Temperature in degrees Fahrenheit.

        Returns:
            A new Temperature instance.
        """
        celsius = (fahrenheit - 32) * 5 / 9
        return cls(celsius)

    def __repr__(self) -> str:
        return f"Temperature({self._celsius:.1f}°C)"

    def __str__(self) -> str:
        return (
            f"{self._celsius:.1f}°C / "
            f"{self.fahrenheit:.1f}°F / "
            f"{self.kelvin:.1f}K"
        )


temp = Temperature(100)
print(f"\n  {temp}")
print(f"  From 72°F: {Temperature.from_fahrenheit(72)}")

# --- Type Hints with Classes ---
print("""
  TYPE HINTS CHEAT SHEET:

  Basic types:
    name: str = "Alice"
    age: int = 30
    price: float = 9.99
    active: bool = True

  Collections:
    names: List[str] = ["Alice", "Bob"]
    ages: Dict[str, int] = {"Alice": 30}
    point: tuple[float, float] = (3.0, 4.0)

  Optional (can be None):
    user: Optional[str] = None

  Classes as types:
    account: BankAccount = BankAccount("Alice")

  Callable:
    handler: Callable[[int, str], bool]
    #         args: int, str  -> returns: bool

  Type hints DON'T enforce anything at runtime — they're
  for documentation and IDE support (autocomplete, linting).
""")

# --- When to comment vs self-documenting code ---
print("""
  COMMENTS vs SELF-DOCUMENTING CODE:

  BAD COMMENT (states the obvious):
    x = x + 1  # increment x by 1

  GOOD COMMENT (explains WHY):
    x = x + 1  # compensate for 0-based indexing in display

  BEST (no comment needed — code explains itself):
    display_index = internal_index + 1

  RULE OF THUMB:
    - Comments explain WHY, not WHAT.
    - If you need to explain WHAT, rename the variable/method.
    - Docstrings explain HOW TO USE (the interface).
    - Inline comments explain WHY (the tricky decisions).
""")


# =============================================================
# 6 - COMPLETE PROJECT: LIBRARY MANAGEMENT SYSTEM
# =============================================================
# This project applies ALL the OOP concepts from the course:
#   - Classes, inheritance, composition, encapsulation
#   - Abstract base classes
#   - Design patterns (Observer, Strategy, Factory)
#   - SOLID principles
#   - Custom exceptions
#   - Type hints and docstrings

print("=" * 60)
print("COMPLETE PROJECT: LIBRARY MANAGEMENT SYSTEM")
print("=" * 60)


# --- Custom Exceptions ---

class LibraryError(Exception):
    """Base exception for all library-related errors."""
    pass


class BookNotFoundError(LibraryError):
    """Raised when a book is not found in the library."""
    pass


class BookNotAvailableError(LibraryError):
    """Raised when trying to borrow an unavailable book."""
    pass


class MaxBooksExceededError(LibraryError):
    """Raised when a member tries to borrow too many books."""
    pass


class BookAlreadyReturnedError(LibraryError):
    """Raised when trying to return a book that isn't borrowed."""
    pass


# --- Enums ---

class BookGenre(Enum):
    """Categories for books."""
    FICTION = auto()
    NON_FICTION = auto()
    SCIENCE = auto()
    TECHNOLOGY = auto()
    HISTORY = auto()
    BIOGRAPHY = auto()
    CHILDREN = auto()


class MemberRole(Enum):
    """Types of library members."""
    STANDARD = auto()
    PREMIUM = auto()
    STUDENT = auto()


# --- Observer Pattern: Notification Service ---

class NotificationService:
    """Observer pattern: publishes events to subscribers.

    Events:
        - "book_borrowed": when a book is checked out
        - "book_returned": when a book is returned
        - "book_overdue": when a book is overdue
        - "new_book_added": when a new book is added
    """

    def __init__(self):
        self._subscribers: Dict[str, List[Callable]] = {}

    def subscribe(self, event: str, callback: Callable) -> None:
        """Subscribe to an event."""
        if event not in self._subscribers:
            self._subscribers[event] = []
        self._subscribers[event].append(callback)

    def unsubscribe(self, event: str, callback: Callable) -> None:
        """Unsubscribe from an event."""
        if event in self._subscribers:
            self._subscribers[event] = [
                cb for cb in self._subscribers[event]
                if cb != callback
            ]

    def notify(self, event: str, data: dict) -> None:
        """Notify all subscribers of an event."""
        for callback in self._subscribers.get(event, []):
            callback(event, data)


# --- Strategy Pattern: Search Strategies ---

class SearchStrategy(ABC):
    """Abstract base for book search strategies."""

    @abstractmethod
    def search(
        self, books: List["Book"], query: str
    ) -> List["Book"]:
        """Search books by the given query string."""
        pass


class SearchByTitle(SearchStrategy):
    """Search books by title (case-insensitive partial match)."""

    def search(
        self, books: List["Book"], query: str
    ) -> List["Book"]:
        query_lower = query.lower()
        return [
            b for b in books
            if query_lower in b.title.lower()
        ]


class SearchByAuthor(SearchStrategy):
    """Search books by author name."""

    def search(
        self, books: List["Book"], query: str
    ) -> List["Book"]:
        query_lower = query.lower()
        return [
            b for b in books
            if query_lower in b.author.lower()
        ]


class SearchByGenre(SearchStrategy):
    """Search books by genre name."""

    def search(
        self, books: List["Book"], query: str
    ) -> List["Book"]:
        query_lower = query.lower()
        return [
            b for b in books
            if query_lower in b.genre.name.lower()
        ]


class SearchByISBN(SearchStrategy):
    """Search books by exact ISBN."""

    def search(
        self, books: List["Book"], query: str
    ) -> List["Book"]:
        return [b for b in books if b.isbn == query]


# --- Factory Pattern: Book Creation ---

class BookFactory:
    """Factory for creating books with common defaults.
    Encapsulates creation logic so clients don't need to
    know all the details."""

    _next_isbn = 1000

    @classmethod
    def _generate_isbn(cls) -> str:
        cls._next_isbn += 1
        return f"978-0-{cls._next_isbn:06d}"

    @classmethod
    def create_fiction(
        cls, title: str, author: str, pages: int = 300
    ) -> "Book":
        """Create a fiction book."""
        return Book(
            isbn=cls._generate_isbn(),
            title=title,
            author=author,
            genre=BookGenre.FICTION,
            pages=pages,
        )

    @classmethod
    def create_textbook(
        cls, title: str, author: str,
        subject: str = "General", pages: int = 500
    ) -> "Book":
        """Create a textbook (non-fiction)."""
        return Book(
            isbn=cls._generate_isbn(),
            title=title,
            author=author,
            genre=BookGenre.NON_FICTION,
            pages=pages,
        )

    @classmethod
    def create_tech_book(
        cls, title: str, author: str, pages: int = 400
    ) -> "Book":
        """Create a technology book."""
        return Book(
            isbn=cls._generate_isbn(),
            title=title,
            author=author,
            genre=BookGenre.TECHNOLOGY,
            pages=pages,
        )


# --- Core Domain Classes ---

@dataclass
class Book:
    """Represents a book in the library.

    Attributes:
        isbn: Unique identifier for the book.
        title: The book's title.
        author: The book's author.
        genre: Category of the book.
        pages: Number of pages.
        is_available: Whether the book can be borrowed.
        borrowed_by: Name of the member who borrowed it.
        due_date: When the book is due back.
    """
    isbn: str
    title: str
    author: str
    genre: BookGenre
    pages: int = 0
    is_available: bool = True
    borrowed_by: Optional[str] = None
    due_date: Optional[datetime] = None

    def __str__(self) -> str:
        status = "Available" if self.is_available else "Borrowed"
        return (
            f"'{self.title}' by {self.author} "
            f"[{self.genre.name}] ({status})"
        )


class Member:
    """Represents a library member.

    Encapsulates member data and enforces borrowing limits
    based on the member's role.
    """

    BORROW_LIMITS = {
        MemberRole.STANDARD: 3,
        MemberRole.PREMIUM: 7,
        MemberRole.STUDENT: 5,
    }

    LOAN_DAYS = {
        MemberRole.STANDARD: 14,
        MemberRole.PREMIUM: 30,
        MemberRole.STUDENT: 21,
    }

    def __init__(
        self, name: str, member_id: str,
        role: MemberRole = MemberRole.STANDARD
    ):
        self.name = name
        self.member_id = member_id
        self.role = role
        self._borrowed_books: List[Book] = []

    @property
    def borrowed_books(self) -> List[Book]:
        return list(self._borrowed_books)

    @property
    def borrow_limit(self) -> int:
        return self.BORROW_LIMITS[self.role]

    @property
    def loan_days(self) -> int:
        return self.LOAN_DAYS[self.role]

    @property
    def can_borrow(self) -> bool:
        return len(self._borrowed_books) < self.borrow_limit

    def add_borrowed_book(self, book: Book) -> None:
        """Track a borrowed book internally."""
        self._borrowed_books.append(book)

    def remove_borrowed_book(self, book: Book) -> None:
        """Remove a book from the borrowed list."""
        self._borrowed_books = [
            b for b in self._borrowed_books if b.isbn != book.isbn
        ]

    def __str__(self) -> str:
        return (
            f"Member({self.name}, {self.role.name}, "
            f"books={len(self._borrowed_books)}/{self.borrow_limit})"
        )


class Library:
    """The main library system. Composes all other components.

    This is the FACADE — it provides a simple interface to
    the complex subsystem of books, members, search, and
    notifications.

    Applied patterns:
        - Observer (NotificationService for events)
        - Strategy (SearchStrategy for flexible search)
        - Factory (BookFactory for book creation)
        - Facade (Library simplifies the subsystem)
    """

    def __init__(self, name: str):
        self.name = name
        self._books: Dict[str, Book] = {}
        self._members: Dict[str, Member] = {}
        self._notifications = NotificationService()
        self._search_strategy: SearchStrategy = SearchByTitle()

    # --- Notification (Observer) ---

    @property
    def notifications(self) -> NotificationService:
        """Expose notification service for subscribing."""
        return self._notifications

    # --- Search (Strategy) ---

    def set_search_strategy(self, strategy: SearchStrategy) -> None:
        """Change the search algorithm at runtime."""
        self._search_strategy = strategy

    def search(self, query: str) -> List[Book]:
        """Search books using the current strategy."""
        return self._search_strategy.search(
            list(self._books.values()), query
        )

    # --- Book Management ---

    def add_book(self, book: Book) -> None:
        """Add a book to the library catalog."""
        self._books[book.isbn] = book
        self._notifications.notify("new_book_added", {
            "book": str(book),
            "isbn": book.isbn,
        })

    def get_book(self, isbn: str) -> Book:
        """Get a book by ISBN. Raises BookNotFoundError."""
        if isbn not in self._books:
            raise BookNotFoundError(
                f"No book with ISBN '{isbn}' found."
            )
        return self._books[isbn]

    def list_available_books(self) -> List[Book]:
        """Return all books that can be borrowed."""
        return [b for b in self._books.values() if b.is_available]

    # --- Member Management ---

    def register_member(self, member: Member) -> None:
        """Register a new library member."""
        self._members[member.member_id] = member

    def get_member(self, member_id: str) -> Member:
        """Get a member by ID."""
        if member_id not in self._members:
            raise LibraryError(
                f"No member with ID '{member_id}' found."
            )
        return self._members[member_id]

    # --- Borrow / Return ---

    def borrow_book(self, member_id: str, isbn: str) -> str:
        """Borrow a book. Enforces all business rules.

        Args:
            member_id: The borrowing member's ID.
            isbn: The book's ISBN.

        Returns:
            A confirmation message.

        Raises:
            BookNotFoundError: If the book doesn't exist.
            BookNotAvailableError: If the book is already out.
            MaxBooksExceededError: If member is at their limit.
        """
        book = self.get_book(isbn)
        member = self.get_member(member_id)

        if not book.is_available:
            raise BookNotAvailableError(
                f"'{book.title}' is currently borrowed by "
                f"{book.borrowed_by}."
            )

        if not member.can_borrow:
            raise MaxBooksExceededError(
                f"{member.name} has reached the limit of "
                f"{member.borrow_limit} books."
            )

        # Process the borrow:
        due_date = datetime.now() + timedelta(days=member.loan_days)
        book.is_available = False
        book.borrowed_by = member.name
        book.due_date = due_date
        member.add_borrowed_book(book)

        self._notifications.notify("book_borrowed", {
            "member": member.name,
            "book": book.title,
            "due_date": due_date.strftime("%Y-%m-%d"),
        })

        return (
            f"{member.name} borrowed '{book.title}'. "
            f"Due: {due_date.strftime('%Y-%m-%d')}"
        )

    def return_book(self, member_id: str, isbn: str) -> str:
        """Return a borrowed book.

        Args:
            member_id: The returning member's ID.
            isbn: The book's ISBN.

        Returns:
            A confirmation message.

        Raises:
            BookAlreadyReturnedError: If book isn't borrowed.
        """
        book = self.get_book(isbn)
        member = self.get_member(member_id)

        if book.is_available:
            raise BookAlreadyReturnedError(
                f"'{book.title}' is not currently borrowed."
            )

        book.is_available = True
        book.borrowed_by = None
        book.due_date = None
        member.remove_borrowed_book(book)

        self._notifications.notify("book_returned", {
            "member": member.name,
            "book": book.title,
        })

        return f"{member.name} returned '{book.title}'."

    def get_library_stats(self) -> dict:
        """Get overall library statistics."""
        total = len(self._books)
        available = len(self.list_available_books())
        return {
            "total_books": total,
            "available_books": available,
            "borrowed_books": total - available,
            "total_members": len(self._members),
        }

    def __str__(self) -> str:
        stats = self.get_library_stats()
        return (
            f"{self.name} Library: "
            f"{stats['total_books']} books, "
            f"{stats['total_members']} members"
        )


# =============================================================
# LIBRARY SYSTEM DEMO
# =============================================================

print("\n--- Library Management System Demo ---\n")

# 1. Create the library
library = Library("City Central")


# 2. Set up notification listeners (Observer pattern)
def on_book_event(event: str, data: dict) -> None:
    """Notification handler that prints all library events."""
    print(f"  [NOTIFICATION] {event}: {data}")


library.notifications.subscribe("book_borrowed", on_book_event)
library.notifications.subscribe("book_returned", on_book_event)
library.notifications.subscribe("new_book_added", on_book_event)

# 3. Add books using the Factory pattern
print("Adding books to the library:")
books = [
    BookFactory.create_fiction(
        "The Great Gatsby", "F. Scott Fitzgerald", 180
    ),
    BookFactory.create_fiction(
        "1984", "George Orwell", 328
    ),
    BookFactory.create_tech_book(
        "Clean Code", "Robert C. Martin", 464
    ),
    BookFactory.create_tech_book(
        "Design Patterns", "Gang of Four", 395
    ),
    BookFactory.create_textbook(
        "Introduction to Algorithms", "Thomas Cormen", 1312
    ),
]

for book in books:
    library.add_book(book)

# 4. Register members
print("\nRegistering members:")
alice = Member("Alice", "M001", MemberRole.PREMIUM)
bob = Member("Bob", "M002", MemberRole.STUDENT)
charlie = Member("Charlie", "M003", MemberRole.STANDARD)

for member in [alice, bob, charlie]:
    library.register_member(member)
    print(f"  Registered: {member}")

# 5. Borrow books
print("\nBorrowing books:")
print(f"  {library.borrow_book('M001', books[0].isbn)}")
print(f"  {library.borrow_book('M001', books[2].isbn)}")
print(f"  {library.borrow_book('M002', books[1].isbn)}")

# 6. Search with different strategies (Strategy pattern)
print("\nSearching by title for 'code':")
library.set_search_strategy(SearchByTitle())
results = library.search("code")
for book in results:
    print(f"  Found: {book}")

print("\nSearching by author for 'orwell':")
library.set_search_strategy(SearchByAuthor())
results = library.search("orwell")
for book in results:
    print(f"  Found: {book}")

print("\nSearching by genre for 'technology':")
library.set_search_strategy(SearchByGenre())
results = library.search("technology")
for book in results:
    print(f"  Found: {book}")

# 7. Return a book
print("\nReturning a book:")
print(f"  {library.return_book('M001', books[0].isbn)}")

# 8. Error handling demonstrations
print("\nError handling demonstrations:")

# Try to borrow an unavailable book:
try:
    library.borrow_book("M003", books[1].isbn)
except BookNotAvailableError as e:
    print(f"  Caught: {e}")

# Try to return an already-returned book:
try:
    library.return_book("M001", books[0].isbn)
except BookAlreadyReturnedError as e:
    print(f"  Caught: {e}")

# Try to find a non-existent book:
try:
    library.get_book("000-0-000000")
except BookNotFoundError as e:
    print(f"  Caught: {e}")

# 9. Library stats
print(f"\nLibrary Status: {library}")
stats = library.get_library_stats()
print(f"  Stats: {stats}")

# 10. List available books
print("\nAvailable books:")
for book in library.list_available_books():
    print(f"  - {book}")

# 11. Member info
print("\nMember details:")
for mid in ["M001", "M002", "M003"]:
    m = library.get_member(mid)
    print(f"  {m}")
    for b in m.borrowed_books:
        print(f"    -> {b.title} (due: {b.due_date.strftime('%Y-%m-%d')})")


# =============================================================
# EXERCISES
# =============================================================

print("\n" + "=" * 60)
print("EXERCISES")
print("=" * 60)

print("""
Exercise 1 - Refactoring: God Class
    You're given this class:

    class ECommerceApp:
        def add_product(self, ...): ...
        def remove_product(self, ...): ...
        def create_order(self, ...): ...
        def calculate_shipping(self, ...): ...
        def process_payment(self, ...): ...
        def send_confirmation_email(self, ...): ...
        def generate_invoice(self, ...): ...
        def update_inventory(self, ...): ...

    Refactor it into at least 4 focused classes:
    ProductCatalog, OrderService, ShippingCalculator,
    PaymentProcessor, EmailService, InvoiceGenerator.
    Each class should have a SINGLE responsibility.

Exercise 2 - Testing: Shopping Cart
    Create a ShoppingCart class with these methods:
      - add_item(name, price, quantity)
      - remove_item(name)
      - get_total() -> float
      - apply_coupon(code, discount_percent)
      - clear()
    Write at least 8 unit tests covering:
      - Adding items increases total
      - Removing items decreases total
      - Empty cart has zero total
      - Coupon reduces total correctly
      - Cannot apply invalid coupon twice
      - Edge cases (remove non-existent item, etc.)

Exercise 3 - Documentation Practice
    Take any class from the OOP course (e.g., the Vehicle
    hierarchy from Topic 4 or BankAccount from this file)
    and add COMPLETE documentation:
      - Module-level docstring
      - Class docstring with Attributes section
      - Method docstrings with Args, Returns, Raises
      - Type hints on every parameter and return type
      - At least one Example in a docstring

Exercise 4 - Extend the Library System
    Add these features to the Library Management System:
      a) Late fee calculation: $0.25/day for overdue books
      b) A ReservationSystem: if a book is borrowed, a member
         can reserve it and get notified when it's returned
      c) A RecommendationEngine that suggests books based on
         a member's borrowing history (same genre/author)
      d) Export library catalog to JSON format

Exercise 5 - Full Project: Student Grade Tracker
    Build a complete system using ALL OOP principles:
      - Student class (name, ID, enrolled courses)
      - Course class (name, code, max capacity)
      - Grade class (student, course, score, letter grade)
      - GradeCalculator with strategies: simple average,
        weighted average, curve grading
      - Notification when a student is at risk (grade < 60)
      - Custom exceptions: CourseFullError, StudentNotEnrolled
      - Full unit tests for all classes
      - Type hints and docstrings throughout
""")


# =============================================================
# COURSE SUMMARY
# =============================================================
print("=" * 60)
print("OOP COURSE SUMMARY")
print("=" * 60)
print("""
  Topic  1: Classes & Objects      - blueprints and instances
  Topic  2: Attributes & Methods   - data and behavior
  Topic  3: Encapsulation          - protecting internals
  Topic  4: Inheritance            - reusing and specializing
  Topic  5: Polymorphism           - same interface, different behavior
  Topic  6: Magic Methods          - operator overloading
  Topic  7: Abstraction            - hiding complexity
  Topic  8: Composition            - "has-a" relationships
  Topic  9: Advanced Topics        - dataclasses, enums, mixins
  Topic 15: Behavioral Patterns    - Observer, Strategy, Command...
  Topic 16: Best Practices         - code smells, testing, docs

  KEY PRINCIPLES:
    S - Single Responsibility (one reason to change)
    O - Open/Closed (open for extension, closed for modification)
    L - Liskov Substitution (subtypes must be substitutable)
    I - Interface Segregation (small, focused interfaces)
    D - Dependency Inversion (depend on abstractions)

  Remember: OOP is a TOOL, not a religion. Use it when it
  makes your code clearer. Mix with functional and procedural
  styles as needed. Write tests. Document your code. And
  above all: keep it simple.
""")

print("All best practices examples completed successfully!")
