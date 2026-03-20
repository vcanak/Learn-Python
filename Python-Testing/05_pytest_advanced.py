"""
05_pytest_advanced.py - Advanced pytest Features
=================================================

This module covers advanced pytest features with detailed explanations,
real-world analogies, and runnable examples using unittest (since pytest
may not be installed). Pytest equivalents are shown in comments.

Topics Covered:
    1. Fixture Composition and Advanced Fixtures
    2. Advanced Parametrize
    3. Plugins Overview
    4. Configuration
    5. Advanced Assertion Patterns
    6. Mocking in pytest

Author: Python Learning Series
"""

import unittest
import os
import tempfile
from unittest.mock import (
    patch, MagicMock, PropertyMock, call, create_autospec
)
from dataclasses import dataclass, field, asdict
from typing import List, Dict, Optional, Any
import unittest.mock
import time
import copy


# ============================================================================
# SECTION 1: FIXTURE COMPOSITION AND ADVANCED FIXTURES
# ============================================================================
#
# REAL-WORLD ANALOGY:
# Think of fixtures like a restaurant kitchen's prep station. Before a chef
# (test) starts cooking, the prep team sets up ingredients, pans, and sauces.
# Some setups depend on others -- you can't make a Caesar salad dressing
# (fixture B) without first having anchovy paste and garlic (fixture A).
# Fixture composition is when one prep step uses the result of another.
#
# In pytest, fixtures can REQUEST other fixtures by name, creating a
# dependency chain. The framework resolves the order automatically.
#
# === FIXTURE BASICS (pytest vs unittest) ===
#
# PYTEST STYLE:
# -------------------------------------------------------
# import pytest
#
# @pytest.fixture
# def database_connection():
#     """Create a database connection."""
#     conn = create_connection("test_db")
#     yield conn          # yield = setup + teardown
#     conn.close()        # teardown happens after yield
#
# @pytest.fixture
# def user_repository(database_connection):
#     """Fixture that USES another fixture (composition)."""
#     return UserRepository(database_connection)
#
# def test_find_user(user_repository):
#     user = user_repository.find_by_id(1)
#     assert user is not None
# -------------------------------------------------------
#
# UNITTEST EQUIVALENT: setUp / tearDown methods, or helper methods.
#
# === FACTORY FIXTURES ===
#
# A factory fixture returns a FUNCTION, not a value. This is like a
# vending machine: the fixture gives you access to the machine, and
# you press buttons to get different items during the test.
#
# PYTEST STYLE:
# -------------------------------------------------------
# @pytest.fixture
# def make_user():
#     """Factory fixture -- returns a function that creates users."""
#     created = []
#     def _make_user(name, role="viewer"):
#         user = User(name=name, role=role)
#         created.append(user)
#         return user
#     yield _make_user
#     for u in created:       # teardown: clean up all created users
#         u.delete()
# -------------------------------------------------------
#
# === PARAMETRIZED FIXTURES ===
#
# PYTEST STYLE:
# -------------------------------------------------------
# @pytest.fixture(params=["sqlite", "postgres", "mysql"])
# def db_engine(request):
#     """Test runs once per param value."""
#     engine = create_engine(request.param)
#     yield engine
#     engine.dispose()
# -------------------------------------------------------
#
# === AUTOUSE FIXTURES ===
#
# Autouse fixtures apply automatically to every test in scope,
# like a security camera that records every room without being asked.
#
# PYTEST STYLE:
# -------------------------------------------------------
# @pytest.fixture(autouse=True)
# def reset_environment():
#     os.environ["MODE"] = "test"
#     yield
#     del os.environ["MODE"]
# -------------------------------------------------------
#
# === CONFTEST.PY DEEP DIVE ===
#
# conftest.py is a special file that pytest auto-discovers. Fixtures
# defined there are available to all tests in the same directory and
# subdirectories -- like a shared pantry in a building.
#
# project/
# +-- conftest.py          <-- fixtures available everywhere
# +-- tests/
# |   +-- conftest.py      <-- fixtures for tests/ only
# |   +-- test_api.py
# |   +-- test_db.py
# +-- integration/
#     +-- conftest.py      <-- fixtures for integration/ only
#     +-- test_e2e.py
#
# Key rules for conftest.py:
# - Must be named exactly "conftest.py" (no other names work)
# - No need to import it -- pytest discovers it automatically
# - Fixtures defined there are available to all test files in the
#   same directory and ALL subdirectories
# - You can have multiple conftest.py files at different levels
# - Lower-level conftest.py fixtures override higher-level ones
# - You can also define hooks, plugins, and local plugins there
#
# Example conftest.py:
# -------------------------------------------------------
# import pytest
#
# @pytest.fixture(scope="session")
# def app_config():
#     """Available to ALL tests in the project."""
#     return {"debug": True, "db_url": "sqlite:///:memory:"}
#
# @pytest.fixture
# def auth_headers():
#     """Available to all tests in this directory + subdirs."""
#     return {"Authorization": "Bearer test-token-123"}
# -------------------------------------------------------
#
# === REQUEST OBJECT ===
#
# The `request` object gives fixtures access to test metadata:
#   - request.param       -> current parameter (parametrized fixtures)
#   - request.node.name   -> name of the test function
#   - request.config      -> pytest configuration
#   - request.fspath      -> path of the test file
#   - request.fixturename -> name of the fixture itself
#   - request.cls         -> the test class (if any)
#   - request.module      -> the test module
#   - request.function    -> the test function
#
# Example with request:
# -------------------------------------------------------
# @pytest.fixture
# def temp_dir(request):
#     """Create a temp dir named after the test."""
#     dir_name = f"test_{request.node.name}"
#     path = os.path.join(tempfile.gettempdir(), dir_name)
#     os.makedirs(path, exist_ok=True)
#     yield path
#     shutil.rmtree(path)
# -------------------------------------------------------


# --- Simulated domain classes for fixture examples ---

class DatabaseConnection:
    """Simulates a database connection."""

    def __init__(self, db_name: str = "test_db"):
        self.db_name = db_name
        self.connected = True
        self._data: Dict[str, Any] = {}

    def execute(self, query: str, params: tuple = ()) -> Any:
        if not self.connected:
            raise ConnectionError("Not connected")
        return {"query": query, "params": params, "status": "ok"}

    def close(self):
        self.connected = False

    def insert(self, table: str, record: dict):
        if table not in self._data:
            self._data[table] = []
        self._data[table].append(record)

    def find(self, table: str, **kwargs) -> List[dict]:
        rows = self._data.get(table, [])
        return [
            r for r in rows
            if all(r.get(k) == v for k, v in kwargs.items())
        ]


class UserRepository:
    """Repository that depends on a database connection."""

    def __init__(self, db: DatabaseConnection):
        self.db = db

    def create_user(self, name: str, role: str = "viewer") -> dict:
        user = {"name": name, "role": role, "active": True}
        self.db.insert("users", user)
        return user

    def find_by_name(self, name: str) -> Optional[dict]:
        results = self.db.find("users", name=name)
        return results[0] if results else None

    def find_by_role(self, role: str) -> List[dict]:
        return self.db.find("users", role=role)

    def deactivate_user(self, name: str) -> bool:
        results = self.db.find("users", name=name)
        if results:
            results[0]["active"] = False
            return True
        return False


# --- Tests demonstrating fixture composition (unittest style) ---

class TestFixtureComposition(unittest.TestCase):
    """
    Demonstrates fixture composition using unittest setUp.

    PYTEST EQUIVALENT:
        @pytest.fixture
        def db():
            conn = DatabaseConnection()
            yield conn
            conn.close()

        @pytest.fixture
        def user_repo(db):          # <-- composition!
            return UserRepository(db)

        def test_create_user(user_repo):
            user = user_repo.create_user("Alice")
            assert user["name"] == "Alice"
    """

    def setUp(self):
        """Equivalent to composed fixtures: db -> user_repo."""
        # Fixture A: database connection
        self.db = DatabaseConnection("test_db")
        # Fixture B: user repository (depends on A)
        self.user_repo = UserRepository(self.db)

    def tearDown(self):
        """Clean up in reverse order of creation."""
        self.db.close()

    def test_create_user(self):
        user = self.user_repo.create_user("Alice", role="admin")
        self.assertEqual(user["name"], "Alice")
        self.assertEqual(user["role"], "admin")

    def test_find_user_by_name(self):
        self.user_repo.create_user("Bob")
        found = self.user_repo.find_by_name("Bob")
        self.assertIsNotNone(found)
        self.assertEqual(found["name"], "Bob")

    def test_find_nonexistent_user(self):
        found = self.user_repo.find_by_name("Ghost")
        self.assertIsNone(found)

    def test_find_by_role(self):
        self.user_repo.create_user("Alice", role="admin")
        self.user_repo.create_user("Bob", role="viewer")
        self.user_repo.create_user("Charlie", role="admin")
        admins = self.user_repo.find_by_role("admin")
        self.assertEqual(len(admins), 2)

    def test_deactivate_user(self):
        self.user_repo.create_user("Alice")
        result = self.user_repo.deactivate_user("Alice")
        self.assertTrue(result)
        user = self.user_repo.find_by_name("Alice")
        self.assertFalse(user["active"])

    def test_deactivate_nonexistent_user(self):
        result = self.user_repo.deactivate_user("Nobody")
        self.assertFalse(result)


# --- Factory Fixture Pattern (unittest style) ---

class TestFactoryFixture(unittest.TestCase):
    """
    Demonstrates the factory fixture pattern.

    Instead of setUp creating one fixed object, we create a factory
    METHOD that tests can call with different arguments.

    REAL-WORLD ANALOGY:
    A factory fixture is like a cookie cutter set. The setUp gives
    you the cutter and the dough. Each test picks a shape (parameters)
    and stamps out its own cookies. The cleanup rolls up the dough
    and washes the cutters.

    PYTEST EQUIVALENT:
        @pytest.fixture
        def make_user(db):
            created = []
            def _make_user(name, role="viewer"):
                user = UserRepository(db).create_user(name, role)
                created.append(user)
                return user
            yield _make_user
            # teardown: cleanup all created users

        def test_admin(make_user):
            admin = make_user("Alice", role="admin")
            assert admin["role"] == "admin"
    """

    def setUp(self):
        self.db = DatabaseConnection()
        self.repo = UserRepository(self.db)

    def _make_user(self, name: str, role: str = "viewer") -> dict:
        """Factory method -- the unittest version of a factory fixture."""
        return self.repo.create_user(name, role)

    def test_create_multiple_users_with_factory(self):
        alice = self._make_user("Alice", role="admin")
        bob = self._make_user("Bob", role="editor")
        charlie = self._make_user("Charlie")  # default role

        self.assertEqual(alice["role"], "admin")
        self.assertEqual(bob["role"], "editor")
        self.assertEqual(charlie["role"], "viewer")

    def test_factory_creates_independent_users(self):
        u1 = self._make_user("User1")
        u2 = self._make_user("User2")
        self.assertNotEqual(u1["name"], u2["name"])

    def test_factory_users_are_findable(self):
        self._make_user("SearchMe", role="admin")
        found = self.repo.find_by_name("SearchMe")
        self.assertIsNotNone(found)
        self.assertEqual(found["role"], "admin")

    def tearDown(self):
        self.db.close()


# --- Autouse Fixture Equivalent ---

class TestAutouseFixtureEquivalent(unittest.TestCase):
    """
    Demonstrates autouse fixture behavior.

    In pytest, autouse=True means the fixture runs for every test
    automatically. In unittest, setUp() already does this.

    REAL-WORLD ANALOGY:
    An autouse fixture is like the automatic hand sanitizer dispenser
    at a hospital entrance. Every person (test) who enters gets
    sanitized whether they asked for it or not. It is a safety net
    that ensures a clean environment.

    PYTEST EQUIVALENT:
        @pytest.fixture(autouse=True)
        def set_test_mode():
            os.environ["APP_MODE"] = "testing"
            yield
            del os.environ["APP_MODE"]
    """

    def setUp(self):
        """Autouse equivalent: runs before every test."""
        self._original_env = os.environ.get("APP_MODE")
        os.environ["APP_MODE"] = "testing"

    def tearDown(self):
        if self._original_env is not None:
            os.environ["APP_MODE"] = self._original_env
        else:
            os.environ.pop("APP_MODE", None)

    def test_env_is_set(self):
        self.assertEqual(os.environ.get("APP_MODE"), "testing")

    def test_env_is_always_testing(self):
        # Even if we modify it during a test, the next setUp resets it
        os.environ["APP_MODE"] = "production"
        self.assertEqual(os.environ["APP_MODE"], "production")


# --- Parametrized Fixture Equivalent ---

class TestParametrizedFixtureEquivalent(unittest.TestCase):
    """
    Demonstrates parametrized fixtures.

    REAL-WORLD ANALOGY:
    A parametrized fixture is like a car wash with multiple settings:
    "basic", "premium", "deluxe". The same wash bay (test) runs
    once for each setting. You write the test once and pytest runs
    it multiple times with different fixture values.

    PYTEST EQUIVALENT:
        @pytest.fixture(params=["sqlite", "postgres", "mysql"])
        def db_engine(request):
            engine = create_engine(request.param)
            yield engine
            engine.dispose()

        def test_connection(db_engine):
            assert db_engine.connected is True
    """

    def test_multiple_database_types(self):
        db_types = ["sqlite", "postgres", "mysql"]

        for db_type in db_types:
            with self.subTest(db_type=db_type):
                db = DatabaseConnection(db_name=f"test_{db_type}")
                self.assertTrue(db.connected)
                self.assertEqual(db.db_name, f"test_{db_type}")
                result = db.execute("SELECT 1")
                self.assertEqual(result["status"], "ok")
                db.close()
                self.assertFalse(db.connected)


# ============================================================================
# SECTION 2: ADVANCED PARAMETRIZE
# ============================================================================
#
# REAL-WORLD ANALOGY:
# Parametrize is like a car crash test facility. Instead of building one
# crash test for one car model, you build one test RIG and then run
# different cars through it. Each car (parameter set) goes through the
# exact same test procedure.
#
# === PARAMETRIZE WITH IDS ===
#
# IDs make test output readable. Without IDs you see:
#   test_add[0]  PASSED
#   test_add[1]  PASSED
# With IDs you see:
#   test_add[positive-addition]  PASSED
#   test_add[negative-plus-positive]  PASSED
#
# PYTEST STYLE:
# -------------------------------------------------------
# @pytest.mark.parametrize("x, y, expected", [
#     pytest.param(2, 3, 5, id="positive-addition"),
#     pytest.param(-1, 1, 0, id="negative-plus-positive"),
#     pytest.param(0, 0, 0, id="zeros"),
# ])
# def test_add(x, y, expected):
#     assert add(x, y) == expected
# -------------------------------------------------------
#
# === INDIRECT PARAMETRIZE ===
#
# Indirect parametrize passes the parameter to a FIXTURE instead of
# directly to the test function. Like ordering a pizza by name -- the
# name goes to the kitchen (fixture) which creates the actual pizza.
#
# PYTEST STYLE:
# -------------------------------------------------------
# @pytest.fixture
# def db_engine(request):
#     return create_engine(request.param)
#
# @pytest.mark.parametrize("db_engine", ["sqlite", "postgres"],
#                          indirect=True)
# def test_connection(db_engine):
#     assert db_engine.is_connected()
# -------------------------------------------------------
#
# === COMBINING MULTIPLE PARAMETRIZE (CARTESIAN PRODUCT) ===
#
# Stacking @pytest.mark.parametrize decorators creates a cartesian
# product -- every combination is tested. Like testing all combinations
# of shirt sizes (S, M, L) and colors (Red, Blue) = 6 tests.
#
# PYTEST STYLE:
# -------------------------------------------------------
# @pytest.mark.parametrize("size", ["S", "M", "L"])
# @pytest.mark.parametrize("color", ["Red", "Blue"])
# def test_shirt(size, color):
#     shirt = Shirt(size, color)
#     assert shirt.is_valid()
# -------------------------------------------------------


def add(a: int, b: int) -> int:
    return a + b


def multiply(a: int, b: int) -> int:
    return a * b


def is_palindrome(s: str) -> bool:
    cleaned = s.lower().replace(" ", "")
    return cleaned == cleaned[::-1]


def categorize_age(age: int) -> str:
    if age < 0:
        raise ValueError("Age cannot be negative")
    elif age < 13:
        return "child"
    elif age < 18:
        return "teenager"
    elif age < 65:
        return "adult"
    else:
        return "senior"


def fizzbuzz(n: int) -> str:
    """Classic FizzBuzz for parametrize demonstrations."""
    if n % 15 == 0:
        return "FizzBuzz"
    elif n % 3 == 0:
        return "Fizz"
    elif n % 5 == 0:
        return "Buzz"
    else:
        return str(n)


class TestParametrizeWithIds(unittest.TestCase):
    """
    Demonstrates pytest.mark.parametrize with ids using subTest.

    PYTEST EQUIVALENT:
        @pytest.mark.parametrize("input_str, expected", [
            pytest.param("racecar", True, id="simple-palindrome"),
            pytest.param("hello", False, id="not-palindrome"),
            pytest.param("A man a plan a canal Panama", True,
                         id="phrase-palindrome"),
            pytest.param("", True, id="empty-string"),
        ])
        def test_is_palindrome(input_str, expected):
            assert is_palindrome(input_str) == expected
    """

    def test_palindrome_parametrized(self):
        test_cases = [
            {"id": "simple-palindrome",
             "input": "racecar", "expected": True},
            {"id": "not-palindrome",
             "input": "hello", "expected": False},
            {"id": "phrase-palindrome",
             "input": "A man a plan a canal Panama",
             "expected": True},
            {"id": "empty-string",
             "input": "", "expected": True},
            {"id": "single-char",
             "input": "x", "expected": True},
            {"id": "two-char-palindrome",
             "input": "aa", "expected": True},
            {"id": "two-char-not-palindrome",
             "input": "ab", "expected": False},
        ]

        for case in test_cases:
            with self.subTest(id=case["id"]):
                result = is_palindrome(case["input"])
                self.assertEqual(
                    result, case["expected"],
                    f"Failed for {case['id']}: "
                    f"is_palindrome({case['input']!r}) = {result}"
                )


class TestParametrizeWithMarks(unittest.TestCase):
    """
    Demonstrates pytest.param with marks.

    REAL-WORLD ANALOGY:
    Marks are like labels on test tubes in a lab. Some tubes are
    marked "expected to fail" (xfail), some "skip on Mondays"
    (skipIf). The lab tech (pytest) reads the labels and handles
    each tube accordingly.

    PYTEST EQUIVALENT:
        @pytest.mark.parametrize("age, expected", [
            pytest.param(5, "child", id="child"),
            pytest.param(15, "teenager", id="teen"),
            pytest.param(30, "adult", id="adult"),
            pytest.param(70, "senior", id="senior"),
            pytest.param(-1, None, id="negative",
                         marks=pytest.mark.xfail(raises=ValueError)),
        ])
        def test_categorize_age(age, expected):
            assert categorize_age(age) == expected
    """

    def test_age_categories(self):
        cases = [
            {"id": "child-age-5", "age": 5, "expected": "child"},
            {"id": "child-age-0", "age": 0, "expected": "child"},
            {"id": "child-age-12", "age": 12, "expected": "child"},
            {"id": "teen-age-13", "age": 13, "expected": "teenager"},
            {"id": "teen-age-17", "age": 17, "expected": "teenager"},
            {"id": "adult-age-18", "age": 18, "expected": "adult"},
            {"id": "adult-age-64", "age": 64, "expected": "adult"},
            {"id": "senior-age-65", "age": 65, "expected": "senior"},
            {"id": "senior-age-100", "age": 100, "expected": "senior"},
        ]
        for case in cases:
            with self.subTest(id=case["id"]):
                self.assertEqual(
                    categorize_age(case["age"]),
                    case["expected"]
                )

    def test_negative_age_raises(self):
        """
        PYTEST EQUIVALENT with xfail mark:
            pytest.param(-1, None,
                         marks=pytest.mark.xfail(raises=ValueError))
        """
        with self.assertRaises(ValueError):
            categorize_age(-1)

    def test_fizzbuzz_parametrized(self):
        """
        PYTEST EQUIVALENT:
            @pytest.mark.parametrize("n, expected", [
                pytest.param(1, "1", id="regular"),
                pytest.param(3, "Fizz", id="fizz"),
                pytest.param(5, "Buzz", id="buzz"),
                pytest.param(15, "FizzBuzz", id="fizzbuzz"),
            ])
            def test_fizzbuzz(n, expected):
                assert fizzbuzz(n) == expected
        """
        cases = [
            {"id": "regular-1", "n": 1, "expected": "1"},
            {"id": "regular-2", "n": 2, "expected": "2"},
            {"id": "fizz-3", "n": 3, "expected": "Fizz"},
            {"id": "fizz-6", "n": 6, "expected": "Fizz"},
            {"id": "buzz-5", "n": 5, "expected": "Buzz"},
            {"id": "buzz-10", "n": 10, "expected": "Buzz"},
            {"id": "fizzbuzz-15", "n": 15, "expected": "FizzBuzz"},
            {"id": "fizzbuzz-30", "n": 30, "expected": "FizzBuzz"},
        ]
        for case in cases:
            with self.subTest(id=case["id"]):
                self.assertEqual(
                    fizzbuzz(case["n"]), case["expected"]
                )


class TestCartesianProduct(unittest.TestCase):
    """
    Demonstrates combining multiple parametrize decorators.

    REAL-WORLD ANALOGY:
    Imagine a paint store testing paint on different surfaces. You have
    3 paint types (matte, gloss, satin) and 4 surface types (wood,
    metal, concrete, drywall). You need to test ALL 12 combinations.
    The cartesian product gives you every pair automatically.

    PYTEST EQUIVALENT (cartesian product):
        @pytest.mark.parametrize("a", [1, 2, 3])
        @pytest.mark.parametrize("b", [10, 20])
        def test_multiply(a, b):
            result = multiply(a, b)
            assert result == a * b

    This generates 3 x 2 = 6 test combinations.
    """

    def test_multiply_cartesian(self):
        a_values = [1, 2, 3]
        b_values = [10, 20]

        for a in a_values:
            for b in b_values:
                with self.subTest(a=a, b=b):
                    result = multiply(a, b)
                    self.assertEqual(result, a * b)

    def test_string_formatting_cartesian(self):
        """
        Cartesian product of templates and values.

        PYTEST EQUIVALENT:
            @pytest.mark.parametrize("template",
                                     ["Hello, {}!", "Goodbye, {}!"])
            @pytest.mark.parametrize("name", ["Alice", "Bob", "Charlie"])
            def test_format(template, name):
                result = template.format(name)
                assert name in result
        """
        templates = ["Hello, {}!", "Goodbye, {}!", "Welcome, {}!"]
        names = ["Alice", "Bob"]

        for template in templates:
            for name in names:
                with self.subTest(template=template, name=name):
                    result = template.format(name)
                    self.assertIn(name, result)

    def test_triple_cartesian_product(self):
        """
        Three-way cartesian product: protocols x hosts x ports.
        3 x 2 x 2 = 12 combinations.

        PYTEST EQUIVALENT:
            @pytest.mark.parametrize("protocol", ["http", "https", "ftp"])
            @pytest.mark.parametrize("host", ["localhost", "example.com"])
            @pytest.mark.parametrize("port", [80, 443])
            def test_url(protocol, host, port):
                url = f"{protocol}://{host}:{port}"
                assert "://" in url
        """
        protocols = ["http", "https", "ftp"]
        hosts = ["localhost", "example.com"]
        ports = [80, 443]

        count = 0
        for protocol in protocols:
            for host in hosts:
                for port in ports:
                    with self.subTest(
                        protocol=protocol, host=host, port=port
                    ):
                        url = f"{protocol}://{host}:{port}"
                        self.assertIn("://", url)
                        self.assertIn(host, url)
                        count += 1

        self.assertEqual(count, 12)  # 3 * 2 * 2


class TestIndirectParametrize(unittest.TestCase):
    """
    Demonstrates indirect parametrize where params go to a fixture.

    REAL-WORLD ANALOGY:
    Indirect parametrize is like a restaurant where you order by
    number ("I'll have the #7"). The number goes to the kitchen
    (fixture), which knows that #7 means "grilled salmon with
    rice". You never describe the full dish -- the kitchen handles it.

    PYTEST EQUIVALENT:
        @pytest.fixture
        def temp_file(request):
            ext = request.param
            path = f"/tmp/test_file.{ext}"
            with open(path, "w") as f:
                f.write("test content")
            yield path
            os.remove(path)

        @pytest.mark.parametrize("temp_file",
                                 [".txt", ".json", ".csv"],
                                 indirect=True)
        def test_file_creation(temp_file):
            assert os.path.exists(temp_file)
    """

    def _make_temp_file(self, extension: str) -> str:
        """Simulates an indirect fixture that receives a parameter."""
        path = os.path.join(
            tempfile.gettempdir(), f"test_file{extension}"
        )
        with open(path, "w") as f:
            f.write("test content")
        return path

    def test_indirect_file_creation(self):
        extensions = [".txt", ".json", ".csv"]

        for ext in extensions:
            with self.subTest(extension=ext):
                path = self._make_temp_file(ext)
                try:
                    self.assertTrue(os.path.exists(path))
                    self.assertTrue(path.endswith(ext))
                    with open(path, "r") as f:
                        content = f.read()
                    self.assertEqual(content, "test content")
                finally:
                    os.remove(path)

    def _make_db_connection(self, db_type: str) -> DatabaseConnection:
        """Indirect fixture: creates different DB configs by type."""
        configs = {
            "sqlite": "test_sqlite.db",
            "postgres": "test_postgres",
            "mysql": "test_mysql",
        }
        db_name = configs.get(db_type, "test_default")
        return DatabaseConnection(db_name=db_name)

    def test_indirect_db_connections(self):
        """
        PYTEST EQUIVALENT:
            @pytest.fixture
            def db(request):
                configs = {"sqlite": "...", "postgres": "...", ...}
                return DatabaseConnection(configs[request.param])

            @pytest.mark.parametrize("db",
                                     ["sqlite", "postgres", "mysql"],
                                     indirect=True)
            def test_db_operations(db):
                assert db.connected
        """
        for db_type in ["sqlite", "postgres", "mysql"]:
            with self.subTest(db_type=db_type):
                db = self._make_db_connection(db_type)
                self.assertTrue(db.connected)
                result = db.execute("SELECT 1")
                self.assertEqual(result["status"], "ok")
                db.close()


# ============================================================================
# SECTION 3: PLUGINS OVERVIEW
# ============================================================================
#
# REAL-WORLD ANALOGY:
# Pytest plugins are like browser extensions. Your browser (pytest) works
# fine on its own, but extensions add superpowers -- ad blocking (pytest-cov
# blocks untested code), speed dial (pytest-xdist speeds things up),
# password managers (pytest-mock manages fake objects).
#
# === pytest-cov (Coverage) ===
#
# WHAT: Measures which lines of your code are executed during tests.
#       Like a highlighter that marks every line your tests touch.
#       Untouched lines = potential bugs hiding in the dark.
#
# INSTALL: pip install pytest-cov
#
# USAGE:
#   # Basic terminal report
#   pytest --cov=mypackage
#
#   # Show missing lines in terminal
#   pytest --cov=mypackage --cov-report=term-missing
#
#   # Generate HTML report (browsable in browser)
#   pytest --cov=mypackage --cov-report=html
#
#   # Fail if coverage drops below 80%
#   pytest --cov=mypackage --cov-fail-under=80
#
#   # Multiple report formats at once
#   pytest --cov=mypackage --cov-report=term-missing --cov-report=html
#
#   # Coverage for specific files
#   pytest --cov=mypackage/core --cov=mypackage/utils
#
# The html report creates a htmlcov/ directory with an index.html.
# Each source file is shown with green (covered) and red (uncovered) lines.
#
# === pytest-xdist (Parallel Execution) ===
#
# WHAT: Runs tests in parallel across multiple CPU cores. Like having
#       multiple cashiers at a grocery store instead of one.
#
# INSTALL: pip install pytest-xdist
#
# USAGE:
#   pytest -n auto          # auto-detect CPU count
#   pytest -n 4             # use 4 workers
#   pytest -n auto --dist loadscope  # group by module
#   pytest -n auto --dist loadgroup  # group by xdist_group mark
#
# CAVEAT: Tests must be independent! Shared state (files, DB) will
# cause race conditions. Use unique temp dirs per worker.
#
# Example with loadgroup:
#   @pytest.mark.xdist_group("database")
#   def test_db_read():
#       ...
#
#   @pytest.mark.xdist_group("database")
#   def test_db_write():
#       ...  # runs on same worker as test_db_read
#
# === pytest-mock (Mocking) ===
#
# WHAT: Provides a `mocker` fixture that wraps unittest.mock with
#       automatic cleanup after each test. Cleaner than @patch decorators.
#
# INSTALL: pip install pytest-mock
#
# USAGE:
#   def test_api(mocker):
#       mock_get = mocker.patch("requests.get")
#       mock_get.return_value.status_code = 200
#       mock_get.return_value.json.return_value = {"data": "test"}
#
#       result = fetch_data()
#
#       mock_get.assert_called_once()
#       assert result == {"data": "test"}
#
# Key methods:
#   mocker.patch("target")         -> replace with Mock
#   mocker.patch.object(obj, "m")  -> replace attribute on object
#   mocker.spy(obj, "method")      -> wrap real method, track calls
#   mocker.stub(name="x")          -> create named stub
#
# === pytest-benchmark (Performance) ===
#
# WHAT: Measures execution time with statistical rigor. Like a
#       stopwatch that runs your code hundreds of times and gives
#       you min, max, mean, stddev, and outlier detection.
#
# INSTALL: pip install pytest-benchmark
#
# USAGE:
#   def test_sort_performance(benchmark):
#       data = list(range(10000, 0, -1))
#       result = benchmark(sorted, data)
#       assert result == list(range(1, 10001))
#
#   # With pedantic mode for more control:
#   def test_precise(benchmark):
#       benchmark.pedantic(
#           my_func,
#           args=(arg1,),
#           rounds=100,
#           warmup_rounds=5,
#           iterations=3
#       )
#
# Output includes: min, max, mean, stddev, median, IQR, rounds.
# Compare runs: pytest-benchmark compare to see regressions.
#
# === pytest-timeout ===
#
# WHAT: Fails tests that exceed a time limit. Prevents infinite loops
#       from hanging your CI pipeline. Like a kitchen timer that
#       beeps when your code has been cooking too long.
#
# INSTALL: pip install pytest-timeout
#
# USAGE:
#   # Per-test timeout via marker
#   @pytest.mark.timeout(5)     # 5 second timeout
#   def test_slow_operation():
#       result = long_running_task()
#       assert result is not None
#
#   # Global timeout via command line
#   pytest --timeout=10          # 10s timeout for all tests
#
#   # Timeout method (signal or thread)
#   pytest --timeout-method=thread  # safer on Windows
#
# === pytest-html (Reports) ===
#
# WHAT: Generates beautiful HTML test reports with pass/fail/skip
#       counts, durations, and optional screenshots.
#
# INSTALL: pip install pytest-html
#
# USAGE:
#   pytest --html=report.html --self-contained-html
#
#   # The --self-contained-html flag embeds CSS/JS in the file so
#   # it can be shared as a single standalone file.
#
#   # Custom metadata in conftest.py:
#   def pytest_html_report_title(report):
#       report.title = "My Project Test Report"
#
# === Other Notable Plugins ===
#
# pytest-randomly   : Randomize test order to find hidden dependencies
# pytest-repeat     : Repeat tests N times (flaky test detection)
# pytest-sugar      : Beautiful progress bar instead of dots
# pytest-django     : Django test integration
# pytest-asyncio    : async/await test support
# pytest-freezegun  : Freeze time in tests


class TestPluginConceptsDemonstration(unittest.TestCase):
    """
    Demonstrates concepts from popular pytest plugins using
    pure unittest. These are simplified versions to show the ideas.
    """

    # --- Coverage concept ---
    def test_coverage_concept(self):
        """
        pytest-cov tracks which lines execute. We simulate
        this by checking if all branches of categorize_age are hit.

        REAL-WORLD ANALOGY:
        Coverage is like a paint job inspector who checks that every
        wall in the house got painted. If you missed the closet,
        the inspector will report "closet: 0% coverage".
        """
        # Ensure we test all branches (full coverage)
        test_ages = [5, 15, 30, 70]
        expected_categories = ["child", "teenager", "adult", "senior"]

        for age, expected in zip(test_ages, expected_categories):
            with self.subTest(age=age):
                self.assertEqual(categorize_age(age), expected)

        # Also cover the error branch
        with self.assertRaises(ValueError):
            categorize_age(-1)

    # --- Timeout concept ---
    def test_timeout_concept(self):
        """
        pytest-timeout prevents tests from running too long.
        We simulate this with a manual time check.

        REAL-WORLD ANALOGY:
        Like a referee's whistle -- if the play (test) takes too
        long, the ref blows the whistle and calls a foul (failure).
        """
        start = time.time()
        # Simulate a fast operation
        result = sum(range(1000))
        elapsed = time.time() - start

        self.assertEqual(result, 499500)
        # Ensure it completed quickly (our "timeout" check)
        self.assertLess(elapsed, 1.0, "Operation took too long!")

    # --- Benchmark concept ---
    def test_benchmark_concept(self):
        """
        pytest-benchmark measures performance statistically.
        We simulate a simple benchmark.

        REAL-WORLD ANALOGY:
        Like a track coach timing a sprinter. One run might be windy,
        so you time 10 runs and calculate the average, best, and
        worst times for an accurate picture.
        """
        times = []
        rounds = 10

        for _ in range(rounds):
            start = time.time()
            sorted(range(1000, 0, -1))
            times.append(time.time() - start)

        avg_time = sum(times) / len(times)
        min_time = min(times)
        max_time = max(times)

        # Just verify sorting works; times are informational
        self.assertGreater(len(times), 0)
        self.assertLessEqual(min_time, avg_time)
        self.assertLessEqual(avg_time, max_time)

    # --- Parallel execution concept ---
    def test_parallel_independence_concept(self):
        """
        pytest-xdist requires tests to be independent. This test
        verifies that two operations don't share state.

        REAL-WORLD ANALOGY:
        Like two chefs in separate kitchens. They can cook at the
        same time because they have their own ingredients and pans.
        But if they shared a single oven, chaos would ensue.
        """
        # Simulate two "parallel" operations with independent state
        db1 = DatabaseConnection("worker_1_db")
        db2 = DatabaseConnection("worker_2_db")

        db1.insert("results", {"value": "from_worker_1"})
        db2.insert("results", {"value": "from_worker_2"})

        # Each database has only its own data (no cross-contamination)
        results1 = db1.find("results")
        results2 = db2.find("results")

        self.assertEqual(len(results1), 1)
        self.assertEqual(results1[0]["value"], "from_worker_1")
        self.assertEqual(len(results2), 1)
        self.assertEqual(results2[0]["value"], "from_worker_2")


# ============================================================================
# SECTION 4: CONFIGURATION
# ============================================================================
#
# REAL-WORLD ANALOGY:
# Configuration files are like the settings on a washing machine. Instead
# of manually selecting temperature, spin speed, and cycle type every
# time, you save a preset. Pytest configuration files save your preferred
# test settings so every team member runs tests the same way.
#
# === pytest.ini (dedicated pytest config) ===
#
# [pytest]
# testpaths = tests integration_tests
# addopts = -v --strict-markers --tb=short
# markers =
#     slow: marks tests as slow (deselect with '-m "not slow"')
#     integration: marks tests requiring external services
#     smoke: critical path tests that must always pass
# python_files = test_*.py check_*.py
# python_classes = Test* Check*
# python_functions = test_* check_*
# filterwarnings =
#     error
#     ignore::DeprecationWarning
# minversion = 7.0
#
# === pyproject.toml (modern approach, one file for everything) ===
#
# [tool.pytest.ini_options]
# testpaths = ["tests"]
# addopts = "-v --strict-markers"
# markers = [
#     "slow: marks tests as slow",
#     "integration: requires external services",
# ]
# minversion = "7.0"
# xfail_strict = true
#
# # Can also configure other tools in the same file:
# [tool.black]
# line-length = 100
#
# [tool.mypy]
# strict = true
#
# === setup.cfg (legacy but still supported) ===
#
# [tool:pytest]
# testpaths = tests
# addopts = -v
#
# === KEY OPTIONS EXPLAINED ===
#
# testpaths: Where pytest looks for tests. Speeds up collection by
#            not scanning the entire project.
#            Example: testpaths = tests functional_tests
#
# addopts: Default command-line options. Like bash aliases for pytest.
#   -v              : verbose output (show test names)
#   --strict-markers: fail if using unregistered markers
#   --tb=short      : shorter tracebacks
#   --tb=line       : one line per failure
#   -x              : stop on first failure
#   --ff            : run previously failed tests first
#   --lf            : run ONLY previously failed tests
#   -q              : quiet output (just dots)
#   --no-header     : suppress the pytest header
#   -p no:warnings  : suppress warnings
#
# markers: Register custom markers to avoid typo-based errors.
#          With --strict-markers, unregistered markers cause errors.
#
# python_files/classes/functions: Customize test discovery patterns.
#   Default: test_*.py / Test* / test_*
#   Custom:  check_*.py / Check* / check_*
#
# === TEST DISCOVERY ===
#
# Pytest discovers tests by:
# 1. Starting from testpaths (or current dir if not set)
# 2. Recursing into directories (unless norecursedirs)
# 3. Finding files matching python_files pattern
# 4. Finding classes matching python_classes pattern
# 5. Finding functions matching python_functions pattern
#
# norecursedirs = .git .tox node_modules venv build dist .eggs
#
# === CONFIGURATION PRECEDENCE ===
#
# If multiple config files exist, pytest uses this priority:
# 1. Command-line arguments (highest priority)
# 2. pytest.ini
# 3. pyproject.toml [tool.pytest.ini_options]
# 4. tox.ini [pytest]
# 5. setup.cfg [tool:pytest] (lowest priority)
#
# Only ONE config file is used -- they do NOT merge.


class TestDiscoveryPatterns(unittest.TestCase):
    """
    Demonstrates how test discovery patterns work.

    In pytest, you can customize which files/classes/functions
    are collected as tests. This test verifies naming conventions.
    """

    def test_naming_convention_check(self):
        """Verify our test methods follow the test_ pattern."""
        test_methods = [
            m for m in dir(self) if m.startswith("test_")
        ]
        self.assertGreater(
            len(test_methods), 0,
            "No test methods found!"
        )

    def test_class_naming_convention(self):
        """Verify test classes follow the Test prefix pattern."""
        class_name = self.__class__.__name__
        self.assertTrue(
            class_name.startswith("Test"),
            f"Class {class_name} doesn't follow Test* pattern"
        )

    def test_file_naming_convention(self):
        """
        In a real project, test files should match the pattern.
        pytest default: test_*.py or *_test.py
        """
        filename = os.path.basename(__file__)
        # Our file starts with a number, which is fine for learning
        # but in a real project you'd use test_*.py
        self.assertTrue(
            filename.endswith(".py"),
            "Test file must be a Python file"
        )


class TestMarkerEquivalents(unittest.TestCase):
    """
    Demonstrates pytest marker equivalents in unittest.

    REAL-WORLD ANALOGY:
    Markers are like colored stickers on boxes in a warehouse.
    Red stickers = fragile (slow tests), green = priority (smoke),
    yellow = needs special equipment (integration). Workers (pytest)
    can filter by sticker color: "only move green boxes today".

    PYTEST EQUIVALENT:
        @pytest.mark.slow
        def test_heavy_computation():
            ...

        @pytest.mark.skip(reason="Not implemented yet")
        def test_future_feature():
            ...

        @pytest.mark.skipIf(sys.platform == "win32",
                            reason="Unix only")
        def test_unix_feature():
            ...

    Run only slow tests:   pytest -m slow
    Skip slow tests:       pytest -m "not slow"
    Run smoke tests:       pytest -m smoke
    Combine:               pytest -m "smoke and not slow"
    """

    @unittest.skipIf(
        os.environ.get("SKIP_SLOW") == "1",
        "Slow tests disabled via SKIP_SLOW env var"
    )
    def test_simulated_slow_marker(self):
        """
        This simulates @pytest.mark.slow.
        Skip with: SKIP_SLOW=1 python -m unittest ...
        """
        total = sum(range(10000))
        self.assertEqual(total, 49995000)

    def test_simulated_smoke_marker(self):
        """
        Simulates @pytest.mark.smoke -- critical tests that always run.
        """
        self.assertTrue(True, "Smoke test: system is alive")

    def test_marker_expression_concept(self):
        """
        pytest -m "smoke and not slow" selects tests with
        the smoke marker but NOT the slow marker.

        This is implemented as boolean expression evaluation.
        We simulate the concept here.
        """
        test_markers = {
            "test_login": {"smoke", "fast"},
            "test_full_report": {"slow", "integration"},
            "test_health_check": {"smoke"},
            "test_db_migration": {"slow", "integration", "smoke"},
        }

        # Simulate: -m "smoke and not slow"
        selected = [
            name for name, markers in test_markers.items()
            if "smoke" in markers and "slow" not in markers
        ]

        self.assertEqual(
            sorted(selected),
            ["test_health_check", "test_login"]
        )


# ============================================================================
# SECTION 5: ADVANCED ASSERTION PATTERNS
# ============================================================================
#
# REAL-WORLD ANALOGY:
# Standard assertions are like checking "is this red?" Advanced
# assertion patterns are like a quality inspector who checks color,
# texture, weight, dimensions, and compares them to a reference sample.
# They help you express complex expectations clearly.
#
# === CUSTOM ASSERTION HELPERS ===
#
# When you repeat the same complex assertion, extract it into a helper.
# This is like creating a specialized measuring tool for a specific task.
# Instead of measuring length, width, and height separately every time,
# you build a jig that checks all three at once.
#
# === ASSERTION INTROSPECTION ===
#
# Pytest rewrites assert statements at import time to provide rich
# failure messages. Plain `assert a == b` in pytest shows both values.
# In unittest, you must use self.assertEqual(a, b) for good messages.
#
# How it works:
# 1. Pytest has an import hook (AST transformation)
# 2. It rewrites `assert expr` to capture intermediate values
# 3. On failure, it shows: assert 3 == 5  (where left=3, right=5)
# 4. For complex expressions like `assert x in container`:
#    it shows the value of x AND the contents of container
#
# This is why pytest's simple `assert` is more powerful than
# unittest's self.assertEqual -- but ONLY when run under pytest.
#
# Example of pytest introspection output:
# -------------------------------------------------------
# def test_example():
#     data = {"name": "Alice", "age": 30}
#     assert data["age"] == 25
#
# # Output:
# # AssertionError: assert 30 == 25
# #  +  where 30 = {'name': 'Alice', 'age': 30}['age']
# -------------------------------------------------------


@dataclass
class Address:
    street: str
    city: str
    state: str
    zip_code: str


@dataclass
class Employee:
    name: str
    email: str
    department: str
    salary: float
    address: Address
    skills: List[str] = field(default_factory=list)


class CustomAssertionMixin:
    """
    Mixin providing custom assertion helpers for complex objects.

    REAL-WORLD ANALOGY:
    Like creating specialized gauges in a factory -- a "go/no-go"
    gauge that checks multiple dimensions at once instead of
    measuring each dimension separately.
    """

    def assert_employee_valid(self, emp: Employee):
        """Custom assertion: checks all validity rules for Employee."""
        self.assertIsInstance(emp.name, str)
        self.assertGreater(len(emp.name), 0, "Name cannot be empty")
        self.assertIn("@", emp.email, "Invalid email format")
        self.assertGreater(
            emp.salary, 0, "Salary must be positive"
        )
        self.assertIsInstance(emp.address, Address)
        self.assertGreater(
            len(emp.address.zip_code), 0,
            "Zip code cannot be empty"
        )

    def assert_dicts_equal_ignoring_keys(
        self, d1: dict, d2: dict, ignore_keys: set
    ):
        """Compare dicts while ignoring specified keys."""
        filtered1 = {
            k: v for k, v in d1.items() if k not in ignore_keys
        }
        filtered2 = {
            k: v for k, v in d2.items() if k not in ignore_keys
        }
        self.assertEqual(filtered1, filtered2)

    def assert_list_contains_subset(
        self, subset: list, full_list: list
    ):
        """Assert that every element in subset exists in full_list."""
        for item in subset:
            self.assertIn(
                item, full_list,
                f"{item!r} not found in list"
            )

    def assert_approximately_equal(
        self, value: float, expected: float, tolerance: float = 0.01
    ):
        """Assert two floats are within a tolerance."""
        diff = abs(value - expected)
        self.assertLessEqual(
            diff, tolerance,
            f"{value} is not within {tolerance} of {expected} "
            f"(diff={diff})"
        )


class TestCustomAssertions(CustomAssertionMixin, unittest.TestCase):
    """
    Demonstrates custom assertion helpers for complex objects.

    PYTEST EQUIVALENT (using helper functions):
        def assert_employee_valid(emp):
            assert len(emp.name) > 0
            assert "@" in emp.email
            assert emp.salary > 0

        def test_employee(make_employee):
            emp = make_employee("Alice")
            assert_employee_valid(emp)
    """

    def _make_employee(
        self, name: str = "Alice", salary: float = 75000.0
    ) -> Employee:
        """Factory for creating test employees."""
        return Employee(
            name=name,
            email=f"{name.lower()}@company.com",
            department="Engineering",
            salary=salary,
            address=Address(
                street="123 Main St",
                city="Springfield",
                state="IL",
                zip_code="62701"
            ),
            skills=["Python", "SQL"]
        )

    def test_valid_employee(self):
        emp = self._make_employee("Alice")
        self.assert_employee_valid(emp)

    def test_employee_with_different_salaries(self):
        salaries = [50000.0, 75000.0, 120000.0]
        for salary in salaries:
            with self.subTest(salary=salary):
                emp = self._make_employee("Test", salary=salary)
                self.assert_employee_valid(emp)

    def test_dict_comparison_ignoring_timestamps(self):
        """Compare API responses ignoring dynamic fields."""
        response1 = {
            "id": 1, "name": "Alice", "created_at": "2026-01-01",
            "updated_at": "2026-01-15"
        }
        response2 = {
            "id": 1, "name": "Alice", "created_at": "2026-03-01",
            "updated_at": "2026-03-19"
        }
        self.assert_dicts_equal_ignoring_keys(
            response1, response2,
            ignore_keys={"created_at", "updated_at"}
        )

    def test_subset_checking(self):
        all_skills = [
            "Python", "SQL", "Docker", "Kubernetes", "AWS"
        ]
        required = ["Python", "SQL"]
        self.assert_list_contains_subset(required, all_skills)

    def test_approximate_equality(self):
        """Useful for floating-point calculations."""
        result = 0.1 + 0.2  # 0.30000000000000004
        self.assert_approximately_equal(result, 0.3, tolerance=0.001)


class TestComplexObjectComparison(unittest.TestCase):
    """
    Demonstrates comparing complex/nested objects.

    REAL-WORLD ANALOGY:
    Like comparing two houses -- you check the floor plan, room
    count, and fixtures, but maybe ignore the paint color
    (timestamps) or the house number (auto-generated IDs).
    """

    def test_dataclass_comparison(self):
        """Dataclasses support equality by default."""
        addr1 = Address("123 Main", "Springfield", "IL", "62701")
        addr2 = Address("123 Main", "Springfield", "IL", "62701")
        self.assertEqual(addr1, addr2)

    def test_dataclass_inequality(self):
        """Dataclasses detect differences in any field."""
        addr1 = Address("123 Main", "Springfield", "IL", "62701")
        addr2 = Address("456 Oak", "Springfield", "IL", "62701")
        self.assertNotEqual(addr1, addr2)

    def test_dataclass_dict_conversion(self):
        """Convert to dict for flexible comparison."""
        emp = Employee(
            name="Alice",
            email="alice@co.com",
            department="Eng",
            salary=80000.0,
            address=Address("123 Main", "City", "ST", "12345"),
            skills=["Python"]
        )
        emp_dict = asdict(emp)
        self.assertEqual(emp_dict["name"], "Alice")
        self.assertIn("address", emp_dict)
        self.assertEqual(emp_dict["address"]["city"], "City")

    def test_nested_dict_comparison(self):
        """Comparing deeply nested dictionaries."""
        config1 = {
            "database": {
                "host": "localhost",
                "port": 5432,
                "credentials": {
                    "user": "admin", "pass": "secret"
                }
            },
            "cache": {"ttl": 300, "backend": "redis"}
        }
        config2 = copy.deepcopy(config1)

        self.assertEqual(config1, config2)

        # Modify a deeply nested value
        config2["database"]["credentials"]["pass"] = "changed"
        self.assertNotEqual(config1, config2)

    def test_list_order_independence(self):
        """Compare lists regardless of order using sets or sorted."""
        expected_skills = ["Python", "SQL", "Docker"]
        actual_skills = ["Docker", "Python", "SQL"]

        # Method 1: Convert to sets (ignores duplicates)
        self.assertEqual(set(expected_skills), set(actual_skills))

        # Method 2: Sort both (preserves duplicate counting)
        self.assertEqual(
            sorted(expected_skills), sorted(actual_skills)
        )

    def test_partial_dict_matching(self):
        """Check that a dict contains expected key-value pairs."""
        response = {
            "status": "success",
            "data": {"id": 42, "name": "Alice"},
            "timestamp": "2026-01-01T00:00:00Z",
            "request_id": "abc-123"
        }

        # We only care about status and data, not timestamp/request_id
        self.assertEqual(response["status"], "success")
        self.assertEqual(response["data"]["name"], "Alice")

        # Alternative: check subset of keys
        expected_subset = {"status": "success"}
        self.assertTrue(
            expected_subset.items() <= response.items(),
            "Response does not contain expected subset"
        )

    def test_list_of_dicts_comparison(self):
        """Compare lists of dicts by a key field."""
        expected = [
            {"id": 1, "name": "Alice"},
            {"id": 2, "name": "Bob"},
        ]
        actual = [
            {"id": 2, "name": "Bob"},
            {"id": 1, "name": "Alice"},
        ]

        # Sort both lists by id for order-independent comparison
        self.assertEqual(
            sorted(expected, key=lambda x: x["id"]),
            sorted(actual, key=lambda x: x["id"])
        )


# ============================================================================
# SECTION 6: MOCKING IN PYTEST
# ============================================================================
#
# REAL-WORLD ANALOGY:
# Mocking is like using a stunt double in a movie. The real actor
# (dependency) is replaced by someone who looks similar but is safer
# and more predictable. The director (test) controls exactly what
# the stunt double does.
#
# === pytest-mock's mocker fixture ===
#
# The mocker fixture wraps unittest.mock but with automatic cleanup.
# No need for `with patch(...)` blocks -- mocker handles teardown.
#
# PYTEST STYLE:
# -------------------------------------------------------
# def test_api_call(mocker):
#     mock_get = mocker.patch("requests.get")
#     mock_get.return_value.status_code = 200
#     mock_get.return_value.json.return_value = {"data": "test"}
#
#     result = my_api_function()
#
#     mock_get.assert_called_once()
#     assert result == {"data": "test"}
# -------------------------------------------------------
#
# UNITTEST EQUIVALENT:
# -------------------------------------------------------
# class TestApi(unittest.TestCase):
#     @patch("requests.get")
#     def test_api_call(self, mock_get):
#         mock_get.return_value.status_code = 200
#         ...
# -------------------------------------------------------
#
# === mocker.patch vs unittest.mock.patch ===
#
# Feature             | mocker.patch        | unittest.mock.patch
# --------------------|--------------------|-----------------------
# Auto-cleanup        | Yes (per test)     | Yes (decorator/context)
# Return value        | Returns Mock       | Returns Mock
# Syntax              | mocker.patch("x")  | @patch("x") or with
# Fixture injection   | Yes (pytest)       | No
# Nesting             | Flat calls         | Nested decorators
# Reset calls         | Auto per test      | Manual or per decorator
# Attribute patching  | mocker.patch.object | patch.object
#
# === mocker.spy ===
#
# spy() wraps the REAL function so it still executes, but you can
# check if/how it was called. Like a wiretap -- the call goes through
# but is recorded.
#
# REAL-WORLD ANALOGY:
# A spy is like a fitness tracker. Your body (the real function) does
# all the work -- running, jumping, sleeping. The tracker just records
# what happened: 5000 steps, 30 min exercise, 7 hours sleep.
#
# PYTEST STYLE:
# -------------------------------------------------------
# def test_with_spy(mocker):
#     spy = mocker.spy(mymodule, "calculate")
#     result = mymodule.process()
#     spy.assert_called_once_with(42)
#     assert result == expected  # real function ran!
# -------------------------------------------------------
#
# === mocker.stub ===
#
# stub() creates a blank Mock with a descriptive name.
# Like a mannequin in a store window -- it has no real function
# but holds the place of a real object.
#
# PYTEST STYLE:
# -------------------------------------------------------
# def test_callback(mocker):
#     callback = mocker.stub(name="on_complete_callback")
#     process(on_complete=callback)
#     callback.assert_called_once_with(status="done")
# -------------------------------------------------------


class EmailService:
    """Service that sends emails (external dependency)."""

    def send(self, to: str, subject: str, body: str) -> bool:
        # In real code, this would connect to SMTP
        raise NotImplementedError(
            "Real email sending not available in tests"
        )

    def send_bulk(
        self, recipients: List[str], subject: str, body: str
    ) -> dict:
        results = {}
        for r in recipients:
            results[r] = self.send(r, subject, body)
        return results


class NotificationService:
    """Service that depends on EmailService."""

    def __init__(self, email_service: EmailService):
        self.email_service = email_service
        self.sent_count = 0

    def notify_user(self, user_email: str, message: str) -> bool:
        success = self.email_service.send(
            to=user_email,
            subject="Notification",
            body=message
        )
        if success:
            self.sent_count += 1
        return success

    def notify_all(self, emails: List[str], message: str) -> int:
        success_count = 0
        for email in emails:
            if self.notify_user(email, message):
                success_count += 1
        return success_count


class PaymentProcessor:
    """Demonstrates more complex mocking scenarios."""

    def __init__(self, gateway):
        self.gateway = gateway
        self.processed = []

    def process_payment(self, amount: float, card: str) -> dict:
        if amount <= 0:
            raise ValueError("Amount must be positive")

        result = self.gateway.charge(amount, card)
        if result["status"] == "approved":
            self.processed.append({
                "amount": amount,
                "card": card[-4:],
                "transaction_id": result["transaction_id"]
            })
        return result

    def refund(self, transaction_id: str) -> bool:
        return self.gateway.refund(transaction_id)

    def get_total_processed(self) -> float:
        return sum(item["amount"] for item in self.processed)


# --- Tests demonstrating mocking patterns ---

class TestMockingBasics(unittest.TestCase):
    """
    Demonstrates basic mocking patterns.

    PYTEST EQUIVALENT (using mocker fixture):
        def test_email_send(mocker):
            mock_email = mocker.patch.object(
                EmailService, 'send', return_value=True
            )
            service = NotificationService(EmailService())
            result = service.notify_user("a@b.com", "Hi")
            assert result is True
            mock_email.assert_called_once()
    """

    def test_mock_email_service(self):
        """Replace EmailService.send with a mock."""
        email_service = EmailService()
        email_service.send = MagicMock(return_value=True)

        notifier = NotificationService(email_service)
        result = notifier.notify_user("user@example.com", "Hello!")

        self.assertTrue(result)
        email_service.send.assert_called_once_with(
            to="user@example.com",
            subject="Notification",
            body="Hello!"
        )

    def test_mock_with_side_effect(self):
        """Mock that behaves differently on each call."""
        email_service = EmailService()
        # First call succeeds, second fails, third succeeds
        email_service.send = MagicMock(
            side_effect=[True, False, True]
        )

        notifier = NotificationService(email_service)
        results = []
        for email in ["a@b.com", "c@d.com", "e@f.com"]:
            results.append(notifier.notify_user(email, "Test"))

        self.assertEqual(results, [True, False, True])
        self.assertEqual(notifier.sent_count, 2)

    def test_mock_raising_exception(self):
        """Mock that raises an exception."""
        email_service = EmailService()
        email_service.send = MagicMock(
            side_effect=ConnectionError("SMTP down")
        )

        notifier = NotificationService(email_service)
        with self.assertRaises(ConnectionError):
            notifier.notify_user("user@example.com", "Test")

    def test_notify_all(self):
        """Test bulk notification with mixed results."""
        email_service = EmailService()
        email_service.send = MagicMock(
            side_effect=[True, True, False, True]
        )

        notifier = NotificationService(email_service)
        count = notifier.notify_all(
            ["a@b.com", "c@d.com", "e@f.com", "g@h.com"],
            "Announcement"
        )

        self.assertEqual(count, 3)  # 3 out of 4 succeeded
        self.assertEqual(email_service.send.call_count, 4)


class TestMockingWithPatch(unittest.TestCase):
    """
    Side-by-side comparison of patch decorator vs mocker.patch.

    mocker.patch (pytest-mock):
        def test_x(mocker):
            m = mocker.patch("module.Class.method")
            ...  # auto-cleanup after test

    @patch (unittest.mock):
        @patch("module.Class.method")
        def test_x(self, mock_method):
            ...  # auto-cleanup via decorator
    """

    def test_payment_approved(self):
        """Test successful payment processing."""
        mock_gateway = MagicMock()
        mock_gateway.charge.return_value = {
            "status": "approved",
            "transaction_id": "txn_001"
        }

        processor = PaymentProcessor(mock_gateway)
        result = processor.process_payment(
            99.99, "4111111111111111"
        )

        self.assertEqual(result["status"], "approved")
        mock_gateway.charge.assert_called_once_with(
            99.99, "4111111111111111"
        )
        self.assertEqual(len(processor.processed), 1)
        self.assertEqual(processor.processed[0]["card"], "1111")

    def test_payment_declined(self):
        """Test declined payment."""
        mock_gateway = MagicMock()
        mock_gateway.charge.return_value = {
            "status": "declined",
            "reason": "insufficient_funds"
        }

        processor = PaymentProcessor(mock_gateway)
        result = processor.process_payment(
            500.00, "4222222222222222"
        )

        self.assertEqual(result["status"], "declined")
        self.assertEqual(len(processor.processed), 0)

    def test_payment_invalid_amount(self):
        """Negative amounts should raise ValueError before gateway."""
        mock_gateway = MagicMock()
        processor = PaymentProcessor(mock_gateway)

        with self.assertRaises(ValueError):
            processor.process_payment(-10.00, "4111111111111111")

        # Gateway should never be called for invalid amounts
        mock_gateway.charge.assert_not_called()

    def test_refund(self):
        """Test refund flow."""
        mock_gateway = MagicMock()
        mock_gateway.refund.return_value = True

        processor = PaymentProcessor(mock_gateway)
        result = processor.refund("txn_001")

        self.assertTrue(result)
        mock_gateway.refund.assert_called_once_with("txn_001")

    def test_multiple_payments_total(self):
        """Test total processed amount after multiple payments."""
        mock_gateway = MagicMock()
        mock_gateway.charge.return_value = {
            "status": "approved",
            "transaction_id": "txn_multi"
        }

        processor = PaymentProcessor(mock_gateway)
        processor.process_payment(50.00, "4111111111111111")
        processor.process_payment(75.00, "4111111111111111")
        processor.process_payment(25.00, "4111111111111111")

        self.assertEqual(processor.get_total_processed(), 150.00)
        self.assertEqual(mock_gateway.charge.call_count, 3)


class TestSpyPattern(unittest.TestCase):
    """
    Demonstrates the spy pattern -- wrapping real functions.

    REAL-WORLD ANALOGY:
    A spy in testing is like a security camera in a store. The
    employees (functions) do their real jobs -- stocking shelves,
    helping customers. The camera just records what happened so
    you can review it later.

    PYTEST EQUIVALENT:
        def test_spy(mocker):
            spy = mocker.spy(math_utils, "add")
            result = math_utils.process(2, 3)
            spy.assert_called_with(2, 3)
            assert result == 5  # real function ran!

    In unittest, we use wraps= to create a spy.
    """

    def test_spy_with_wraps(self):
        """
        Use wraps= to spy on a real function.
        The real function executes but calls are recorded.
        """
        real_db = DatabaseConnection()

        # Spy on the insert method -- still calls real method
        original_insert = real_db.insert
        real_db.insert = MagicMock(wraps=original_insert)

        # Use the object normally
        real_db.insert("users", {"name": "Alice"})
        real_db.insert("users", {"name": "Bob"})

        # Verify calls were made (spy recorded them)
        self.assertEqual(real_db.insert.call_count, 2)
        real_db.insert.assert_any_call(
            "users", {"name": "Alice"}
        )

        # Real data was inserted (function actually ran!)
        results = real_db.find("users", name="Alice")
        self.assertEqual(len(results), 1)

    def test_spy_on_execute(self):
        """Spy on the execute method to verify queries."""
        real_db = DatabaseConnection()
        original_execute = real_db.execute
        real_db.execute = MagicMock(wraps=original_execute)

        # Execute a query
        result = real_db.execute("SELECT * FROM users", (1,))

        # Verify the call was recorded
        real_db.execute.assert_called_once_with(
            "SELECT * FROM users", (1,)
        )
        # And the real function actually ran
        self.assertEqual(result["status"], "ok")

    def test_stub_pattern(self):
        """
        Stub pattern: create a simple mock with a name.

        PYTEST EQUIVALENT:
            callback = mocker.stub(name="on_complete")
        """
        on_complete = MagicMock(name="on_complete_callback")
        on_error = MagicMock(name="on_error_callback")

        # Simulate a process that calls callbacks
        def process_with_callbacks(data, on_success, on_fail):
            try:
                result = sum(data)
                on_success(result)
            except TypeError:
                on_fail("Invalid data")

        process_with_callbacks([1, 2, 3], on_complete, on_error)

        on_complete.assert_called_once_with(6)
        on_error.assert_not_called()

    def test_stub_error_path(self):
        """Test the error callback path."""
        on_complete = MagicMock(name="on_complete_callback")
        on_error = MagicMock(name="on_error_callback")

        def process_with_callbacks(data, on_success, on_fail):
            try:
                result = sum(data)
                on_success(result)
            except TypeError:
                on_fail("Invalid data")

        # Pass invalid data to trigger error callback
        process_with_callbacks(
            [1, "two", 3], on_complete, on_error
        )

        on_complete.assert_not_called()
        on_error.assert_called_once_with("Invalid data")


class TestPatchContextManager(unittest.TestCase):
    """
    Demonstrates patching with context managers.

    REAL-WORLD ANALOGY:
    Context manager patching is like temporary road detours.
    The detour (mock) is in place only within the 'with' block,
    then traffic (code) returns to the original route. This is
    the safest form of patching because the scope is explicit.
    """

    def test_patch_os_environ(self):
        """Patch environment variables temporarily."""
        with patch.dict(
            os.environ,
            {"API_KEY": "test-key-123", "DEBUG": "true"}
        ):
            self.assertEqual(
                os.environ["API_KEY"], "test-key-123"
            )
            self.assertEqual(os.environ["DEBUG"], "true")

        # Outside the patch, original env is restored
        self.assertNotIn("API_KEY", os.environ)

    def test_patch_builtin_open(self):
        """Patch file reading without touching the filesystem."""
        fake_content = "line1\nline2\nline3"
        m = unittest.mock.mock_open(read_data=fake_content)

        with patch("builtins.open", m):
            with open("fake_file.txt", "r") as f:
                content = f.read()

        self.assertEqual(content, fake_content)
        m.assert_called_once_with("fake_file.txt", "r")

    def test_multiple_patches(self):
        """
        Multiple patches at once.

        PYTEST EQUIVALENT:
            def test_x(mocker):
                m1 = mocker.patch("service.send_email")
                m2 = mocker.patch("service.log_event")
                ...  # much flatter than nesting!
        """
        mock_email = MagicMock(return_value=True)

        email_svc = EmailService()
        email_svc.send = mock_email

        notifier = NotificationService(email_svc)
        notifier.notify_user("a@b.com", "Hello")

        mock_email.assert_called_once()


class TestPropertyMocking(unittest.TestCase):
    """Demonstrates mocking properties and special attributes."""

    def test_mock_property(self):
        """
        Mock a property on a class.

        REAL-WORLD ANALOGY:
        Mocking a property is like putting a fake price tag on an
        item during testing. The item's real price is $100, but
        for the test you label it $10 to verify the discount logic.

        PYTEST EQUIVALENT:
            def test_prop(mocker):
                mocker.patch.object(
                    type(obj), 'name',
                    new_callable=PropertyMock,
                    return_value='Mocked'
                )
        """

        class Config:
            @property
            def api_url(self):
                return "https://production.api.com"

        config = Config()
        with patch.object(
            type(config), "api_url",
            new_callable=PropertyMock,
            return_value="https://test.api.com"
        ):
            self.assertEqual(
                config.api_url, "https://test.api.com"
            )

        # Outside patch, original value is restored
        self.assertEqual(
            config.api_url, "https://production.api.com"
        )

    def test_call_args_inspection(self):
        """Inspect how a mock was called in detail."""
        mock_func = MagicMock()

        mock_func("hello", count=1)
        mock_func("world", count=2)
        mock_func("done", count=3)

        # Check total call count
        self.assertEqual(mock_func.call_count, 3)

        # Check specific calls
        expected_calls = [
            call("hello", count=1),
            call("world", count=2),
            call("done", count=3),
        ]
        mock_func.assert_has_calls(expected_calls)

        # Check the last call
        mock_func.assert_called_with("done", count=3)

    def test_create_autospec(self):
        """
        create_autospec creates a mock that enforces the real API.
        If you call a method with wrong arguments, it raises TypeError.

        REAL-WORLD ANALOGY:
        autospec is like hiring a body double who must match the
        actor's height, weight, and appearance exactly. A regular
        mock is any stand-in; autospec ensures it matches the original.
        """
        mock_db = create_autospec(DatabaseConnection)

        # This works because DatabaseConnection has execute()
        mock_db.execute.return_value = {"status": "ok"}
        result = mock_db.execute("SELECT 1")
        self.assertEqual(result["status"], "ok")

        # The mock enforces the spec
        self.assertTrue(hasattr(mock_db, "execute"))
        self.assertTrue(hasattr(mock_db, "close"))
        self.assertTrue(hasattr(mock_db, "insert"))


# ============================================================================
# SECTION 7: EXERCISES
# ============================================================================
#
# Five exercises to practice advanced pytest concepts.
# Each exercise has a problem description and a solution.
#

# ----------------------------------------------------------------------------
# Exercise 1: Factory Fixture
# ----------------------------------------------------------------------------
# Problem: Create a factory method that generates Product objects
# with customizable name, price, and category. Write tests that use
# the factory to create products and verify their attributes.
# Include tests for discount calculations and the is_expensive check.
#
# REAL-WORLD ANALOGY: A product assembly line where you can configure
# what comes off the belt -- same machine, different settings.

@dataclass
class Product:
    name: str
    price: float
    category: str
    in_stock: bool = True

    def apply_discount(self, percent: float) -> float:
        if not 0 <= percent <= 100:
            raise ValueError("Discount must be between 0 and 100")
        return round(self.price * (1 - percent / 100), 2)

    def is_expensive(self, threshold: float = 100.0) -> bool:
        return self.price > threshold


class TestExercise1Solution(unittest.TestCase):
    """Exercise 1 Solution: Factory fixture for Products."""

    def _make_product(
        self,
        name: str = "Widget",
        price: float = 29.99,
        category: str = "Electronics",
        in_stock: bool = True
    ) -> Product:
        """Factory method -- equivalent to a pytest factory fixture."""
        return Product(
            name=name, price=price,
            category=category, in_stock=in_stock
        )

    def test_default_product(self):
        product = self._make_product()
        self.assertEqual(product.name, "Widget")
        self.assertEqual(product.price, 29.99)
        self.assertTrue(product.in_stock)

    def test_custom_product(self):
        product = self._make_product(
            name="Laptop", price=999.99, category="Computers"
        )
        self.assertEqual(product.name, "Laptop")
        self.assertTrue(product.is_expensive())

    def test_discount(self):
        product = self._make_product(price=100.0)
        discounted = product.apply_discount(20)
        self.assertAlmostEqual(discounted, 80.0)

    def test_discount_50_percent(self):
        product = self._make_product(price=200.0)
        discounted = product.apply_discount(50)
        self.assertAlmostEqual(discounted, 100.0)

    def test_zero_discount(self):
        product = self._make_product(price=50.0)
        discounted = product.apply_discount(0)
        self.assertAlmostEqual(discounted, 50.0)

    def test_full_discount(self):
        product = self._make_product(price=50.0)
        discounted = product.apply_discount(100)
        self.assertAlmostEqual(discounted, 0.0)

    def test_invalid_discount(self):
        product = self._make_product()
        with self.assertRaises(ValueError):
            product.apply_discount(150)
        with self.assertRaises(ValueError):
            product.apply_discount(-10)

    def test_out_of_stock_product(self):
        product = self._make_product(in_stock=False)
        self.assertFalse(product.in_stock)

    def test_is_expensive_boundary(self):
        """Test the boundary condition for is_expensive."""
        cheap = self._make_product(price=100.0)
        expensive = self._make_product(price=100.01)
        self.assertFalse(cheap.is_expensive())
        self.assertTrue(expensive.is_expensive())

    def test_is_expensive_custom_threshold(self):
        product = self._make_product(price=50.0)
        self.assertTrue(product.is_expensive(threshold=25.0))
        self.assertFalse(product.is_expensive(threshold=100.0))


# ----------------------------------------------------------------------------
# Exercise 2: Parametrized Tests with Edge Cases
# ----------------------------------------------------------------------------
# Problem: Write parametrized tests for a function that validates
# email addresses. Cover normal cases, edge cases, and invalid inputs.

def validate_email(email: str) -> bool:
    """Simple email validation."""
    if not isinstance(email, str):
        return False
    if len(email) < 3:
        return False
    if email.count("@") != 1:
        return False
    local, domain = email.split("@")
    if not local or not domain:
        return False
    if "." not in domain:
        return False
    if domain.startswith(".") or domain.endswith("."):
        return False
    return True


class TestExercise2Solution(unittest.TestCase):
    """Exercise 2 Solution: Parametrized email validation tests."""

    def test_valid_emails(self):
        """
        PYTEST EQUIVALENT:
            @pytest.mark.parametrize("email", [
                pytest.param("user@example.com", id="simple"),
                pytest.param("first.last@example.com", id="dotted"),
                pytest.param("user+tag@example.com", id="plus-tag"),
                pytest.param("user@sub.example.com", id="subdomain"),
                pytest.param("a@b.co", id="short"),
            ])
            def test_valid_email(email):
                assert validate_email(email) is True
        """
        valid_cases = [
            {"id": "simple", "email": "user@example.com"},
            {"id": "with-dots",
             "email": "first.last@example.com"},
            {"id": "with-plus", "email": "user+tag@example.com"},
            {"id": "subdomain",
             "email": "user@sub.example.com"},
            {"id": "short-domain", "email": "a@b.co"},
            {"id": "numbers", "email": "user123@test.org"},
            {"id": "hyphens",
             "email": "my-name@my-domain.com"},
        ]
        for case in valid_cases:
            with self.subTest(id=case["id"]):
                self.assertTrue(
                    validate_email(case["email"]),
                    f"Expected {case['email']} to be valid"
                )

    def test_invalid_emails(self):
        """
        PYTEST EQUIVALENT:
            @pytest.mark.parametrize("email", [
                pytest.param("userexample.com", id="no-at"),
                pytest.param("user@@example.com", id="double-at"),
                ...
            ])
            def test_invalid_email(email):
                assert validate_email(email) is False
        """
        invalid_cases = [
            {"id": "no-at", "email": "userexample.com"},
            {"id": "double-at", "email": "user@@example.com"},
            {"id": "no-domain-dot", "email": "user@example"},
            {"id": "empty-local", "email": "@example.com"},
            {"id": "empty-domain", "email": "user@"},
            {"id": "too-short", "email": "ab"},
            {"id": "dot-start-domain", "email": "u@.com"},
            {"id": "dot-end-domain", "email": "u@com."},
        ]
        for case in invalid_cases:
            with self.subTest(id=case["id"]):
                self.assertFalse(
                    validate_email(case["email"]),
                    f"Expected {case['email']} to be invalid"
                )

    def test_non_string_inputs(self):
        """
        PYTEST EQUIVALENT:
            @pytest.mark.parametrize("bad_input", [
                pytest.param(None, id="none"),
                pytest.param(123, id="int"),
                pytest.param([], id="list"),
            ])
            def test_non_string(bad_input):
                assert validate_email(bad_input) is False
        """
        for bad_input in [None, 123, [], {}, True, 0.5]:
            with self.subTest(input=type(bad_input).__name__):
                self.assertFalse(validate_email(bad_input))


# ----------------------------------------------------------------------------
# Exercise 3: Mocking External API Calls
# ----------------------------------------------------------------------------
# Problem: Write tests for a WeatherService that fetches data from
# an external API. Mock the API calls and test success/failure/edge cases.

class WeatherAPI:
    """Simulates an external weather API."""

    def get_temperature(self, city: str) -> float:
        raise NotImplementedError("Real API call")

    def get_forecast(self, city: str, days: int) -> list:
        raise NotImplementedError("Real API call")


class WeatherService:
    """Service that processes weather data."""

    def __init__(self, api: WeatherAPI):
        self.api = api

    def is_freezing(self, city: str) -> bool:
        temp = self.api.get_temperature(city)
        return temp <= 0.0

    def get_weekly_avg(self, city: str) -> float:
        forecast = self.api.get_forecast(city, 7)
        if not forecast:
            raise ValueError("No forecast data available")
        return sum(forecast) / len(forecast)

    def compare_cities(self, city1: str, city2: str) -> str:
        t1 = self.api.get_temperature(city1)
        t2 = self.api.get_temperature(city2)
        if t1 > t2:
            return city1
        elif t2 > t1:
            return city2
        else:
            return "same"

    def get_max_temperature(self, city: str) -> float:
        forecast = self.api.get_forecast(city, 7)
        if not forecast:
            raise ValueError("No forecast data available")
        return max(forecast)


class TestExercise3Solution(unittest.TestCase):
    """Exercise 3 Solution: Mocking external API calls."""

    def setUp(self):
        self.mock_api = MagicMock(spec=WeatherAPI)
        self.service = WeatherService(self.mock_api)

    def test_is_freezing_true(self):
        self.mock_api.get_temperature.return_value = -5.0
        self.assertTrue(self.service.is_freezing("Moscow"))
        self.mock_api.get_temperature.assert_called_with("Moscow")

    def test_is_freezing_false(self):
        self.mock_api.get_temperature.return_value = 25.0
        self.assertFalse(self.service.is_freezing("Miami"))

    def test_is_freezing_at_zero(self):
        self.mock_api.get_temperature.return_value = 0.0
        self.assertTrue(self.service.is_freezing("Border"))

    def test_weekly_average(self):
        self.mock_api.get_forecast.return_value = [
            20, 22, 19, 25, 23, 21, 24
        ]
        avg = self.service.get_weekly_avg("Paris")
        self.assertAlmostEqual(avg, 22.0)

    def test_weekly_average_empty(self):
        self.mock_api.get_forecast.return_value = []
        with self.assertRaises(ValueError):
            self.service.get_weekly_avg("Nowhere")

    def test_compare_cities(self):
        self.mock_api.get_temperature.side_effect = [30.0, 15.0]
        warmer = self.service.compare_cities("Miami", "Boston")
        self.assertEqual(warmer, "Miami")

    def test_compare_cities_second_warmer(self):
        self.mock_api.get_temperature.side_effect = [10.0, 25.0]
        warmer = self.service.compare_cities("Boston", "Miami")
        self.assertEqual(warmer, "Miami")

    def test_compare_cities_same_temp(self):
        self.mock_api.get_temperature.side_effect = [20.0, 20.0]
        result = self.service.compare_cities("CityA", "CityB")
        self.assertEqual(result, "same")

    def test_api_failure(self):
        """Test behavior when API raises an exception."""
        self.mock_api.get_temperature.side_effect = (
            ConnectionError("API unreachable")
        )
        with self.assertRaises(ConnectionError):
            self.service.is_freezing("Nowhere")

    def test_max_temperature(self):
        self.mock_api.get_forecast.return_value = [
            18, 22, 35, 28, 19, 30, 25
        ]
        max_temp = self.service.get_max_temperature("Desert")
        self.assertEqual(max_temp, 35)


# ----------------------------------------------------------------------------
# Exercise 4: Custom Assertion Helper for JSON Responses
# ----------------------------------------------------------------------------
# Problem: Build a custom assertion helper that validates JSON API
# responses. It should check status code, required fields, and
# data types. Write tests using it.

class APIResponse:
    """Simulates an HTTP API response."""

    def __init__(
        self, status_code: int, body: dict, headers: dict = None
    ):
        self.status_code = status_code
        self.body = body
        self.headers = headers or {
            "Content-Type": "application/json"
        }

    def to_json(self) -> dict:
        return self.body


class APIAssertionMixin:
    """
    Custom assertion helpers for API response testing.

    REAL-WORLD ANALOGY:
    These helpers are like quality control checklists at a factory.
    Instead of checking every dimension individually, the QC team
    has pre-built checklists: "success response checklist",
    "error response checklist", "paginated response checklist".
    """

    def assert_success_response(
        self, response: APIResponse,
        required_fields: List[str] = None
    ):
        """Assert response is successful with required fields."""
        self.assertIn(
            response.status_code, [200, 201],
            f"Expected 2xx, got {response.status_code}"
        )
        body = response.to_json()
        if required_fields:
            for field_name in required_fields:
                self.assertIn(
                    field_name, body,
                    f"Missing required field: {field_name}"
                )

    def assert_error_response(
        self, response: APIResponse,
        expected_status: int = None,
        expected_message: str = None
    ):
        """Assert response is an error with expected details."""
        self.assertGreaterEqual(response.status_code, 400)
        if expected_status:
            self.assertEqual(
                response.status_code, expected_status
            )
        if expected_message:
            body = response.to_json()
            self.assertIn("error", body)
            self.assertIn(expected_message, body["error"])

    def assert_paginated_response(
        self, response: APIResponse,
        min_items: int = 0, max_items: int = None
    ):
        """Assert response contains paginated data."""
        body = response.to_json()
        self.assertIn("items", body)
        self.assertIn("total", body)
        items_count = len(body["items"])
        self.assertGreaterEqual(items_count, min_items)
        if max_items is not None:
            self.assertLessEqual(items_count, max_items)


class TestExercise4Solution(
    APIAssertionMixin, unittest.TestCase
):
    """Exercise 4 Solution: Custom assertion helpers for API."""

    def test_success_response(self):
        response = APIResponse(200, {
            "id": 1, "name": "Alice",
            "email": "alice@example.com"
        })
        self.assert_success_response(
            response,
            required_fields=["id", "name", "email"]
        )

    def test_created_response(self):
        response = APIResponse(201, {
            "id": 42, "message": "Created"
        })
        self.assert_success_response(
            response, required_fields=["id"]
        )

    def test_error_response_404(self):
        response = APIResponse(404, {
            "error": "User not found"
        })
        self.assert_error_response(
            response,
            expected_status=404,
            expected_message="not found"
        )

    def test_error_response_500(self):
        response = APIResponse(500, {
            "error": "Internal server error"
        })
        self.assert_error_response(
            response, expected_status=500
        )

    def test_error_response_403(self):
        response = APIResponse(403, {
            "error": "Access forbidden"
        })
        self.assert_error_response(
            response,
            expected_status=403,
            expected_message="forbidden"
        )

    def test_paginated_response(self):
        response = APIResponse(200, {
            "items": [{"id": 1}, {"id": 2}, {"id": 3}],
            "total": 100,
            "page": 1,
            "per_page": 3
        })
        self.assert_paginated_response(
            response, min_items=1, max_items=10
        )

    def test_empty_paginated_response(self):
        response = APIResponse(200, {
            "items": [],
            "total": 0
        })
        self.assert_paginated_response(
            response, min_items=0
        )

    def test_full_page_response(self):
        items = [{"id": i} for i in range(25)]
        response = APIResponse(200, {
            "items": items,
            "total": 250,
            "page": 1,
            "per_page": 25
        })
        self.assert_paginated_response(
            response, min_items=25, max_items=25
        )


# ----------------------------------------------------------------------------
# Exercise 5: Integration-Style Test with Fixtures and Mocks
# ----------------------------------------------------------------------------
# Problem: Create a mini e-commerce order system. Write tests that
# combine factory fixtures, mocks (for payment), and parametrized
# subtests (for different order scenarios).
#
# REAL-WORLD ANALOGY: Testing a restaurant from order to delivery --
# the kitchen (inventory) is real, but the payment terminal is mocked.
# You test that the full flow works: check stock -> charge card ->
# update inventory -> return receipt.

@dataclass
class OrderItem:
    product: Product
    quantity: int

    @property
    def subtotal(self) -> float:
        return self.product.price * self.quantity


class Inventory:
    """Tracks product stock levels."""

    def __init__(self):
        self._stock: Dict[str, int] = {}

    def add_stock(self, product_name: str, quantity: int):
        current = self._stock.get(product_name, 0)
        self._stock[product_name] = current + quantity

    def check_stock(self, product_name: str) -> int:
        return self._stock.get(product_name, 0)

    def reserve(self, product_name: str, quantity: int) -> bool:
        available = self.check_stock(product_name)
        if available >= quantity:
            self._stock[product_name] = available - quantity
            return True
        return False


class OrderService:
    """Processes orders using inventory and payment."""

    def __init__(self, inventory: Inventory, payment_gateway):
        self.inventory = inventory
        self.payment_gateway = payment_gateway

    def place_order(
        self, items: List[OrderItem], card: str
    ) -> dict:
        # Check inventory
        for item in items:
            if not self.inventory.reserve(
                item.product.name, item.quantity
            ):
                return {
                    "status": "failed",
                    "reason": (
                        f"Insufficient stock: "
                        f"{item.product.name}"
                    )
                }

        # Calculate total
        total = sum(item.subtotal for item in items)

        # Process payment
        payment_result = self.payment_gateway.charge(total, card)
        if payment_result["status"] != "approved":
            # Restore inventory on payment failure
            for item in items:
                self.inventory.add_stock(
                    item.product.name, item.quantity
                )
            return {
                "status": "failed",
                "reason": "Payment declined"
            }

        return {
            "status": "success",
            "total": total,
            "transaction_id": payment_result["transaction_id"],
            "items_count": len(items)
        }


class TestExercise5Solution(unittest.TestCase):
    """
    Exercise 5 Solution: Integration test combining factory fixtures,
    mocks, and parametrized subtests.
    """

    def setUp(self):
        """Set up real inventory and mock payment gateway."""
        # Real fixture: inventory
        self.inventory = Inventory()

        # Mock fixture: payment gateway
        self.mock_gateway = MagicMock()
        self.mock_gateway.charge.return_value = {
            "status": "approved",
            "transaction_id": "txn_test_001"
        }

        # Service under test (composed fixtures)
        self.order_service = OrderService(
            self.inventory, self.mock_gateway
        )

    def _make_product(
        self, name: str = "Widget", price: float = 10.0
    ) -> Product:
        """Factory fixture for products."""
        return Product(
            name=name, price=price, category="General"
        )

    def _stock_product(
        self, name: str, price: float, quantity: int
    ) -> Product:
        """Factory that creates and stocks a product."""
        product = self._make_product(name, price)
        self.inventory.add_stock(name, quantity)
        return product

    def test_successful_order(self):
        widget = self._stock_product("Widget", 10.0, 100)
        items = [OrderItem(product=widget, quantity=2)]
        result = self.order_service.place_order(items, "4111")

        self.assertEqual(result["status"], "success")
        self.assertEqual(result["total"], 20.0)
        self.assertEqual(
            self.inventory.check_stock("Widget"), 98
        )
        self.mock_gateway.charge.assert_called_once_with(
            20.0, "4111"
        )

    def test_insufficient_stock(self):
        widget = self._stock_product("Widget", 10.0, 1)
        items = [OrderItem(product=widget, quantity=5)]
        result = self.order_service.place_order(items, "4111")

        self.assertEqual(result["status"], "failed")
        self.assertIn("Insufficient stock", result["reason"])
        # Payment should NOT have been attempted
        self.mock_gateway.charge.assert_not_called()

    def test_payment_declined_restores_inventory(self):
        """When payment fails, reserved stock should be restored."""
        self.mock_gateway.charge.return_value = {
            "status": "declined",
            "reason": "insufficient_funds"
        }

        widget = self._stock_product("Widget", 10.0, 10)
        items = [OrderItem(product=widget, quantity=3)]
        result = self.order_service.place_order(items, "4111")

        self.assertEqual(result["status"], "failed")
        self.assertEqual(result["reason"], "Payment declined")
        # Stock should be fully restored
        self.assertEqual(
            self.inventory.check_stock("Widget"), 10
        )

    def test_multi_item_order(self):
        widget = self._stock_product("Widget", 10.0, 50)
        gadget = self._stock_product("Gadget", 25.0, 20)

        items = [
            OrderItem(product=widget, quantity=3),
            OrderItem(product=gadget, quantity=2),
        ]
        result = self.order_service.place_order(items, "4111")

        self.assertEqual(result["status"], "success")
        # 3 * 10 + 2 * 25 = 80
        self.assertEqual(result["total"], 80.0)
        self.assertEqual(result["items_count"], 2)
        self.assertEqual(
            self.inventory.check_stock("Widget"), 47
        )
        self.assertEqual(
            self.inventory.check_stock("Gadget"), 18
        )

    def test_order_scenarios_parametrized(self):
        """
        Parametrized subtest covering multiple order scenarios.

        PYTEST EQUIVALENT:
            @pytest.mark.parametrize("qty, price, expected_total", [
                (1, 10.0, 10.0),
                (5, 20.0, 100.0),
                (10, 5.0, 50.0),
            ])
            def test_order_total(qty, price, expected_total, ...):
                ...
        """
        scenarios = [
            {"id": "single-cheap", "qty": 1,
             "price": 10.0, "expected_total": 10.0},
            {"id": "bulk-medium", "qty": 5,
             "price": 20.0, "expected_total": 100.0},
            {"id": "many-cheap", "qty": 10,
             "price": 5.0, "expected_total": 50.0},
            {"id": "single-expensive", "qty": 1,
             "price": 999.99, "expected_total": 999.99},
        ]

        for scenario in scenarios:
            with self.subTest(id=scenario["id"]):
                # Fresh inventory for each subtest
                inv = Inventory()
                inv.add_stock("Item", 100)

                mock_gw = MagicMock()
                mock_gw.charge.return_value = {
                    "status": "approved",
                    "transaction_id": (
                        f"txn_{scenario['id']}"
                    )
                }

                svc = OrderService(inv, mock_gw)
                product = Product(
                    name="Item",
                    price=scenario["price"],
                    category="Test"
                )
                items = [OrderItem(
                    product=product,
                    quantity=scenario["qty"]
                )]
                result = svc.place_order(items, "4111")

                self.assertEqual(
                    result["status"], "success"
                )
                self.assertAlmostEqual(
                    result["total"],
                    scenario["expected_total"]
                )

    def test_exact_stock_order(self):
        """Order exactly the amount in stock."""
        widget = self._stock_product("Widget", 15.0, 5)
        items = [OrderItem(product=widget, quantity=5)]
        result = self.order_service.place_order(items, "4111")

        self.assertEqual(result["status"], "success")
        self.assertEqual(result["total"], 75.0)
        self.assertEqual(
            self.inventory.check_stock("Widget"), 0
        )

    def test_zero_stock_order(self):
        """Order a product with zero stock."""
        widget = self._make_product("Widget", 10.0)
        # Don't add any stock
        items = [OrderItem(product=widget, quantity=1)]
        result = self.order_service.place_order(items, "4111")

        self.assertEqual(result["status"], "failed")
        self.assertIn("Insufficient stock", result["reason"])


# ============================================================================
# SUMMARY: PYTEST vs UNITTEST QUICK REFERENCE
# ============================================================================
#
# Feature                | pytest                    | unittest
# -----------------------|---------------------------|----------------------
# Fixtures               | @pytest.fixture + yield   | setUp / tearDown
# Fixture composition    | Param injection           | Manual in setUp
# Factory fixtures       | Return a function         | Helper method
# Parametrize            | @pytest.mark.parametrize  | subTest loop
# Parametrize IDs        | pytest.param(id="...")     | subTest(id="...")
# Cartesian product      | Stack decorators          | Nested loops
# Markers                | @pytest.mark.xxx          | @skip, @skipIf
# Assertions             | assert x == y             | self.assertEqual
# Assertion introspection| Automatic (AST rewrite)   | N/A
# Mocking (mocker)       | mocker.patch()            | @patch / MagicMock
# Spy                    | mocker.spy()              | MagicMock(wraps=)
# Stub                   | mocker.stub()             | MagicMock(name=)
# Config file            | pytest.ini / pyproject     | N/A (unittest.cfg)
# Plugins                | pip install pytest-xxx    | N/A
# Coverage               | pytest-cov                | coverage.py
# Parallel               | pytest-xdist              | N/A
# HTML report            | pytest-html               | N/A
#
# ============================================================================
# KEY TAKEAWAYS
# ============================================================================
#
# 1. FIXTURE COMPOSITION: Fixtures can depend on other fixtures, forming
#    a dependency graph that pytest resolves automatically. In unittest,
#    you manually wire dependencies in setUp.
#
# 2. FACTORY FIXTURES: Return a callable from a fixture when tests need
#    to create objects with different parameters. This keeps tests DRY
#    while remaining flexible.
#
# 3. PARAMETRIZE: Eliminates copy-paste tests. Use ids for readable
#    output, pytest.param for marks, and stack decorators for cartesian
#    products. unittest.subTest is the equivalent.
#
# 4. PLUGINS: pytest's ecosystem is vast. The most essential plugins
#    are pytest-cov (coverage), pytest-xdist (parallel), and
#    pytest-mock (cleaner mocking). Each is a pip install away.
#
# 5. CONFIGURATION: Use pyproject.toml for modern projects. Register
#    markers, set testpaths, and use addopts to standardize how
#    your team runs tests.
#
# 6. ASSERTION PATTERNS: Build custom assertion helpers for domain
#    objects. pytest's assertion introspection makes plain `assert`
#    powerful, but custom helpers improve readability regardless.
#
# 7. MOCKING: pytest-mock's mocker fixture provides cleaner syntax
#    than unittest.mock decorators. The spy pattern (wraps=) lets
#    you observe real function calls without replacing them.
#
# ============================================================================

if __name__ == '__main__':
    unittest.main(verbosity=2)
