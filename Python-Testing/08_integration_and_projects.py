"""
08 - Integration Testing and Complete Projects
================================================

Welcome to the eighth lesson in our Python Testing series!

In previous lessons, we tested individual pieces of code (unit testing).
Now we'll test how those pieces WORK TOGETHER (integration testing),
and build complete projects with comprehensive test suites.

Think of it this way:
    Unit testing = Testing each instrument in an orchestra separately
    Integration testing = Testing the orchestra playing together

This lesson covers:
    1. Integration Testing Concepts
    2. Testing Database Operations (SQLite)
    3. Testing File-Based Applications
    4. Testing API Clients
    5. Complete Project 1: Bank Account System
    6. Complete Project 2: Task Manager
    7. Test Report and Summary

Requirements: Python 3.8+ (all modules are built-in)
"""

# ============================================================
# IMPORTS — All imports at the top (flake8 compliant)
# ============================================================
import csv
import json
import os
import sqlite3
import tempfile
import unittest
from dataclasses import dataclass, field, asdict
from typing import List, Optional
from unittest.mock import Mock


# ============================================================
# SECTION 1: Integration Testing Concepts
# ============================================================
#
# What is Integration Testing?
# ----------------------------
# Unit tests check individual functions or classes in isolation.
# Integration tests check that multiple units work together.
#
# THE ORCHESTRA ANALOGY:
#
# Imagine you're a concert organizer:
#
#   Unit tests are like auditioning each musician separately.
#   "Can the violinist play this piece?" YES.
#   "Can the drummer keep the beat?" YES.
#
#   Integration tests are like a rehearsal.
#   "Can the violinist and drummer play TOGETHER?" Maybe not!
#   The violinist might play too fast for the drummer.
#
#   End-to-end tests are like the actual concert.
#   "Does the full orchestra sound good in front of an audience?"
#
# In software:
#   Unit test: Does my function calculate tax correctly?
#   Integration test: Does my function work with the database?
#   End-to-end test: Can a user complete a purchase?
#
# Why Integration Tests Matter:
#   - Two units can each pass their tests but FAIL together
#   - Real bugs often live in the CONNECTIONS between components
#   - They catch issues like data format mismatches
#
# Integration Test Characteristics:
#   - Slower than unit tests (use real databases, files, etc.)
#   - More setup and teardown required
#   - Test the "glue" between components
#   - Closer to real-world usage
# ============================================================


# ============================================================
# SECTION 2: Testing Database Operations
# ============================================================
#
# Databases are the backbone of most applications. Testing them
# requires special care because:
#   1. Tests must not affect the real database
#   2. Each test needs a clean starting state
#   3. Tests must clean up after themselves
#
# Solution: Use SQLite in-memory databases (:memory:)
# They are created fresh for each test and disappear when closed.
# Like writing on a whiteboard — you can erase and start fresh.
# ============================================================


class UserDatabase:
    """
    A user database that performs CRUD operations using SQLite.

    CRUD = Create, Read, Update, Delete
    These are the four basic operations for any database.
    """

    def __init__(self, db_path=":memory:"):
        """
        Initialize the database connection.

        Args:
            db_path: Path to the database file.
                     Use ":memory:" for an in-memory database.
        """
        self.db_path = db_path
        self.conn = sqlite3.connect(db_path)
        self.conn.row_factory = sqlite3.Row
        self._create_tables()

    def _create_tables(self):
        """Create the users table if it doesn't exist."""
        self.conn.execute("""
            CREATE TABLE IF NOT EXISTS users (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                username TEXT UNIQUE NOT NULL,
                email TEXT NOT NULL,
                age INTEGER,
                active INTEGER DEFAULT 1,
                created_at TEXT DEFAULT CURRENT_TIMESTAMP
            )
        """)
        self.conn.commit()

    def create_user(self, username, email, age=None):
        """
        Create a new user.

        Returns:
            The ID of the newly created user.

        Raises:
            ValueError: If username already exists.
        """
        try:
            cursor = self.conn.execute(
                "INSERT INTO users (username, email, age) "
                "VALUES (?, ?, ?)",
                (username, email, age)
            )
            self.conn.commit()
            return cursor.lastrowid
        except sqlite3.IntegrityError:
            raise ValueError(
                f"Username '{username}' already exists"
            )

    def get_user(self, user_id):
        """
        Get a user by ID.

        Returns:
            A dict with user data, or None if not found.
        """
        cursor = self.conn.execute(
            "SELECT * FROM users WHERE id = ?", (user_id,)
        )
        row = cursor.fetchone()
        if row:
            return dict(row)
        return None

    def get_user_by_username(self, username):
        """Get a user by username."""
        cursor = self.conn.execute(
            "SELECT * FROM users WHERE username = ?", (username,)
        )
        row = cursor.fetchone()
        if row:
            return dict(row)
        return None

    def update_user(self, user_id, **kwargs):
        """
        Update user fields.

        Args:
            user_id: The ID of the user to update.
            **kwargs: Fields to update (email, age, active).

        Returns:
            True if a user was updated, False if not found.
        """
        allowed = {"email", "age", "active"}
        fields = {k: v for k, v in kwargs.items() if k in allowed}
        if not fields:
            raise ValueError("No valid fields to update")

        set_clause = ", ".join(f"{k} = ?" for k in fields)
        values = list(fields.values()) + [user_id]

        cursor = self.conn.execute(
            f"UPDATE users SET {set_clause} WHERE id = ?",
            values
        )
        self.conn.commit()
        return cursor.rowcount > 0

    def delete_user(self, user_id):
        """
        Delete a user by ID.

        Returns:
            True if a user was deleted, False if not found.
        """
        cursor = self.conn.execute(
            "DELETE FROM users WHERE id = ?", (user_id,)
        )
        self.conn.commit()
        return cursor.rowcount > 0

    def list_users(self, active_only=False):
        """
        List all users.

        Args:
            active_only: If True, only return active users.
        """
        if active_only:
            cursor = self.conn.execute(
                "SELECT * FROM users WHERE active = 1"
            )
        else:
            cursor = self.conn.execute("SELECT * FROM users")
        return [dict(row) for row in cursor.fetchall()]

    def count_users(self):
        """Return the total number of users."""
        cursor = self.conn.execute(
            "SELECT COUNT(*) as count FROM users"
        )
        return cursor.fetchone()["count"]

    def close(self):
        """Close the database connection."""
        self.conn.close()


class TestUserDatabaseCreate(unittest.TestCase):
    """Test CREATE operations."""

    def setUp(self):
        """Create a fresh in-memory database for each test."""
        self.db = UserDatabase(":memory:")

    def tearDown(self):
        """Close the database connection after each test."""
        self.db.close()

    def test_create_user_returns_id(self):
        user_id = self.db.create_user("alice", "alice@mail.com")
        self.assertIsInstance(user_id, int)
        self.assertGreater(user_id, 0)

    def test_create_user_with_age(self):
        user_id = self.db.create_user("bob", "bob@mail.com", age=25)
        user = self.db.get_user(user_id)
        self.assertEqual(user["age"], 25)

    def test_create_user_without_age(self):
        user_id = self.db.create_user("carol", "carol@mail.com")
        user = self.db.get_user(user_id)
        self.assertIsNone(user["age"])

    def test_create_duplicate_username_raises(self):
        self.db.create_user("alice", "alice1@mail.com")
        with self.assertRaises(ValueError) as ctx:
            self.db.create_user("alice", "alice2@mail.com")
        self.assertIn("already exists", str(ctx.exception))

    def test_auto_increment_ids(self):
        id1 = self.db.create_user("user1", "u1@mail.com")
        id2 = self.db.create_user("user2", "u2@mail.com")
        self.assertEqual(id2, id1 + 1)


class TestUserDatabaseRead(unittest.TestCase):
    """Test READ operations."""

    def setUp(self):
        self.db = UserDatabase(":memory:")
        self.user_id = self.db.create_user(
            "alice", "alice@mail.com", age=30
        )

    def tearDown(self):
        self.db.close()

    def test_get_user_by_id(self):
        user = self.db.get_user(self.user_id)
        self.assertIsNotNone(user)
        self.assertEqual(user["username"], "alice")
        self.assertEqual(user["email"], "alice@mail.com")

    def test_get_nonexistent_user(self):
        user = self.db.get_user(9999)
        self.assertIsNone(user)

    def test_get_user_by_username(self):
        user = self.db.get_user_by_username("alice")
        self.assertIsNotNone(user)
        self.assertEqual(user["email"], "alice@mail.com")

    def test_get_user_by_unknown_username(self):
        user = self.db.get_user_by_username("nobody")
        self.assertIsNone(user)

    def test_list_users(self):
        self.db.create_user("bob", "bob@mail.com")
        users = self.db.list_users()
        self.assertEqual(len(users), 2)

    def test_count_users(self):
        self.db.create_user("bob", "bob@mail.com")
        self.db.create_user("carol", "carol@mail.com")
        self.assertEqual(self.db.count_users(), 3)


class TestUserDatabaseUpdate(unittest.TestCase):
    """Test UPDATE operations."""

    def setUp(self):
        self.db = UserDatabase(":memory:")
        self.user_id = self.db.create_user(
            "alice", "alice@mail.com", age=30
        )

    def tearDown(self):
        self.db.close()

    def test_update_email(self):
        self.db.update_user(self.user_id, email="new@mail.com")
        user = self.db.get_user(self.user_id)
        self.assertEqual(user["email"], "new@mail.com")

    def test_update_age(self):
        self.db.update_user(self.user_id, age=31)
        user = self.db.get_user(self.user_id)
        self.assertEqual(user["age"], 31)

    def test_update_multiple_fields(self):
        self.db.update_user(
            self.user_id, email="new@mail.com", age=35
        )
        user = self.db.get_user(self.user_id)
        self.assertEqual(user["email"], "new@mail.com")
        self.assertEqual(user["age"], 35)

    def test_update_nonexistent_user(self):
        result = self.db.update_user(9999, email="x@y.com")
        self.assertFalse(result)

    def test_update_no_valid_fields_raises(self):
        with self.assertRaises(ValueError):
            self.db.update_user(self.user_id, invalid_field="x")

    def test_deactivate_user(self):
        self.db.update_user(self.user_id, active=0)
        user = self.db.get_user(self.user_id)
        self.assertEqual(user["active"], 0)


class TestUserDatabaseDelete(unittest.TestCase):
    """Test DELETE operations."""

    def setUp(self):
        self.db = UserDatabase(":memory:")
        self.user_id = self.db.create_user(
            "alice", "alice@mail.com"
        )

    def tearDown(self):
        self.db.close()

    def test_delete_user(self):
        result = self.db.delete_user(self.user_id)
        self.assertTrue(result)
        self.assertIsNone(self.db.get_user(self.user_id))

    def test_delete_nonexistent_user(self):
        result = self.db.delete_user(9999)
        self.assertFalse(result)

    def test_delete_reduces_count(self):
        self.db.create_user("bob", "bob@mail.com")
        self.assertEqual(self.db.count_users(), 2)
        self.db.delete_user(self.user_id)
        self.assertEqual(self.db.count_users(), 1)


class TestUserDatabaseIntegration(unittest.TestCase):
    """
    Integration tests: test multiple operations working together.
    These tests simulate real user workflows.
    """

    def setUp(self):
        self.db = UserDatabase(":memory:")

    def tearDown(self):
        self.db.close()

    def test_full_user_lifecycle(self):
        """Create -> Read -> Update -> Delete."""
        # Create
        user_id = self.db.create_user(
            "alice", "alice@mail.com", age=30
        )

        # Read
        user = self.db.get_user(user_id)
        self.assertEqual(user["username"], "alice")

        # Update
        self.db.update_user(user_id, email="newalice@mail.com")
        user = self.db.get_user(user_id)
        self.assertEqual(user["email"], "newalice@mail.com")

        # Delete
        self.db.delete_user(user_id)
        self.assertIsNone(self.db.get_user(user_id))

    def test_active_users_filter(self):
        """Create users, deactivate some, list active only."""
        self.db.create_user("alice", "a@mail.com")
        bob_id = self.db.create_user("bob", "b@mail.com")
        self.db.create_user("carol", "c@mail.com")

        # Deactivate Bob
        self.db.update_user(bob_id, active=0)

        active = self.db.list_users(active_only=True)
        self.assertEqual(len(active), 2)
        usernames = [u["username"] for u in active]
        self.assertNotIn("bob", usernames)


# ============================================================
# SECTION 3: Testing File-Based Applications
# ============================================================
#
# Many applications read and write files. Testing these requires:
#   1. Temporary files that don't pollute your filesystem
#   2. Cleanup after tests
#   3. Cross-platform compatibility
#
# Python's tempfile module is perfect for this.
# Think of tempfile like a scratch pad — use it and throw it away.
# ============================================================


class TodoApp:
    """
    A simple to-do application that saves to a file.
    Demonstrates file-based application testing.
    """

    def __init__(self, filepath):
        self.filepath = filepath
        self.todos = []
        self._load()

    def _load(self):
        """Load todos from file."""
        if os.path.exists(self.filepath):
            with open(self.filepath, 'r') as f:
                self.todos = json.load(f)
        else:
            self.todos = []

    def _save(self):
        """Save todos to file."""
        with open(self.filepath, 'w') as f:
            json.dump(self.todos, f, indent=2)

    def add(self, title, priority="medium"):
        """Add a new to-do item."""
        if not title.strip():
            raise ValueError("Title cannot be empty")
        todo = {
            "id": len(self.todos) + 1,
            "title": title.strip(),
            "priority": priority,
            "done": False,
        }
        self.todos.append(todo)
        self._save()
        return todo

    def complete(self, todo_id):
        """Mark a to-do as complete."""
        for todo in self.todos:
            if todo["id"] == todo_id:
                todo["done"] = True
                self._save()
                return True
        raise KeyError(f"Todo with id {todo_id} not found")

    def delete(self, todo_id):
        """Delete a to-do item."""
        for i, todo in enumerate(self.todos):
            if todo["id"] == todo_id:
                self.todos.pop(i)
                self._save()
                return True
        raise KeyError(f"Todo with id {todo_id} not found")

    def list_todos(self, show_done=True):
        """List all to-do items."""
        if show_done:
            return list(self.todos)
        return [t for t in self.todos if not t["done"]]

    def pending_count(self):
        """Count pending (not done) items."""
        return sum(1 for t in self.todos if not t["done"])

    def get_by_priority(self, priority):
        """Get todos by priority level."""
        return [t for t in self.todos if t["priority"] == priority]


class TestTodoApp(unittest.TestCase):
    """
    Test the TodoApp using temporary files.
    Each test gets a fresh temp file that is cleaned up afterwards.
    """

    def setUp(self):
        """Create a temporary file for the todo app."""
        self.temp_fd, self.temp_path = tempfile.mkstemp(
            suffix=".json"
        )
        os.close(self.temp_fd)
        # Remove the file so TodoApp starts fresh
        os.unlink(self.temp_path)
        self.app = TodoApp(self.temp_path)

    def tearDown(self):
        """Remove the temporary file."""
        if os.path.exists(self.temp_path):
            os.unlink(self.temp_path)

    def test_add_todo(self):
        todo = self.app.add("Buy milk")
        self.assertEqual(todo["title"], "Buy milk")
        self.assertFalse(todo["done"])

    def test_add_todo_with_priority(self):
        todo = self.app.add("Fix bug", priority="high")
        self.assertEqual(todo["priority"], "high")

    def test_add_empty_title_raises(self):
        with self.assertRaises(ValueError):
            self.app.add("")

    def test_add_whitespace_title_raises(self):
        with self.assertRaises(ValueError):
            self.app.add("   ")

    def test_complete_todo(self):
        todo = self.app.add("Task")
        self.app.complete(todo["id"])
        todos = self.app.list_todos()
        self.assertTrue(todos[0]["done"])

    def test_complete_nonexistent_raises(self):
        with self.assertRaises(KeyError):
            self.app.complete(999)

    def test_delete_todo(self):
        todo = self.app.add("Delete me")
        self.app.delete(todo["id"])
        self.assertEqual(len(self.app.list_todos()), 0)

    def test_delete_nonexistent_raises(self):
        with self.assertRaises(KeyError):
            self.app.delete(999)

    def test_list_hides_done(self):
        self.app.add("Task 1")
        todo2 = self.app.add("Task 2")
        self.app.complete(todo2["id"])
        pending = self.app.list_todos(show_done=False)
        self.assertEqual(len(pending), 1)
        self.assertEqual(pending[0]["title"], "Task 1")

    def test_pending_count(self):
        self.app.add("Task 1")
        todo2 = self.app.add("Task 2")
        self.app.add("Task 3")
        self.app.complete(todo2["id"])
        self.assertEqual(self.app.pending_count(), 2)

    def test_get_by_priority(self):
        self.app.add("Low task", priority="low")
        self.app.add("High task 1", priority="high")
        self.app.add("High task 2", priority="high")
        high = self.app.get_by_priority("high")
        self.assertEqual(len(high), 2)

    def test_persistence_across_instances(self):
        """
        Data should survive creating a new TodoApp instance
        pointing to the same file — like reopening an app.
        """
        self.app.add("Persistent task")
        # Create new instance pointing to same file
        app2 = TodoApp(self.temp_path)
        todos = app2.list_todos()
        self.assertEqual(len(todos), 1)
        self.assertEqual(todos[0]["title"], "Persistent task")


# --- 3b. CSV Round-Trip Testing ---

def write_csv_data(filepath, headers, rows):
    """Write data to a CSV file."""
    with open(filepath, 'w', newline='') as f:
        writer = csv.writer(f)
        writer.writerow(headers)
        writer.writerows(rows)


def read_csv_data(filepath):
    """Read data from a CSV file. Returns (headers, rows)."""
    with open(filepath, 'r', newline='') as f:
        reader = csv.reader(f)
        headers = next(reader)
        rows = [row for row in reader]
    return headers, rows


def write_json_data(filepath, data):
    """Write data to a JSON file."""
    with open(filepath, 'w') as f:
        json.dump(data, f, indent=2)


def read_json_data(filepath):
    """Read data from a JSON file."""
    with open(filepath, 'r') as f:
        return json.load(f)


class TestCSVRoundTrip(unittest.TestCase):
    """Test that data survives a write-then-read cycle (round trip)."""

    def setUp(self):
        self.temp_fd, self.temp_path = tempfile.mkstemp(
            suffix=".csv"
        )
        os.close(self.temp_fd)

    def tearDown(self):
        if os.path.exists(self.temp_path):
            os.unlink(self.temp_path)

    def test_csv_round_trip(self):
        headers = ["name", "age", "city"]
        rows = [
            ["Alice", "30", "Istanbul"],
            ["Bob", "25", "London"],
            ["Carol", "35", "Paris"],
        ]
        write_csv_data(self.temp_path, headers, rows)
        read_headers, read_rows = read_csv_data(self.temp_path)
        self.assertEqual(read_headers, headers)
        self.assertEqual(read_rows, rows)

    def test_csv_empty_rows(self):
        headers = ["id", "value"]
        rows = []
        write_csv_data(self.temp_path, headers, rows)
        read_headers, read_rows = read_csv_data(self.temp_path)
        self.assertEqual(read_headers, headers)
        self.assertEqual(read_rows, [])


class TestJSONRoundTrip(unittest.TestCase):
    """Test JSON round trips."""

    def setUp(self):
        self.temp_fd, self.temp_path = tempfile.mkstemp(
            suffix=".json"
        )
        os.close(self.temp_fd)

    def tearDown(self):
        if os.path.exists(self.temp_path):
            os.unlink(self.temp_path)

    def test_json_round_trip_dict(self):
        data = {"name": "Alice", "scores": [95, 87, 92]}
        write_json_data(self.temp_path, data)
        result = read_json_data(self.temp_path)
        self.assertEqual(result, data)

    def test_json_round_trip_list(self):
        data = [1, 2, 3, "four", None, True]
        write_json_data(self.temp_path, data)
        result = read_json_data(self.temp_path)
        self.assertEqual(result, data)

    def test_json_round_trip_nested(self):
        data = {
            "users": [
                {"name": "Alice", "tags": ["admin", "user"]},
                {"name": "Bob", "tags": ["user"]},
            ]
        }
        write_json_data(self.temp_path, data)
        result = read_json_data(self.temp_path)
        self.assertEqual(result, data)


# ============================================================
# SECTION 4: Testing API Clients
# ============================================================
#
# API clients talk to external servers. In tests, we DON'T want
# to make real HTTP calls because:
#   1. The server might be down
#   2. It slows down tests
#   3. It might cost money (API fees)
#   4. Results might change (weather, stock prices)
#
# Solution: Mock the HTTP layer!
# Think of it like testing a phone — you mock the cell tower.
# ============================================================


class WeatherClient:
    """
    A weather API client.
    In production, http_client would be 'requests' or similar.
    We use dependency injection so we can easily mock it.
    """

    def __init__(self, http_client, api_key="test-key"):
        self.http_client = http_client
        self.api_key = api_key
        self.base_url = "https://api.weather.example.com"

    def get_current_weather(self, city):
        """
        Get current weather for a city.

        Returns:
            dict with temp, description, humidity, etc.

        Raises:
            ValueError: If city is not found.
            ConnectionError: If API returns a server error.
        """
        url = f"{self.base_url}/current?city={city}"
        response = self.http_client.get(
            url, headers={"Authorization": f"Bearer {self.api_key}"}
        )

        if response.status_code == 200:
            data = response.json()
            return {
                "city": city,
                "temperature": data["main"]["temp"],
                "description": data["weather"]["description"],
                "humidity": data["main"]["humidity"],
            }
        elif response.status_code == 404:
            raise ValueError(f"City not found: {city}")
        else:
            raise ConnectionError(
                f"API error: {response.status_code}"
            )

    def get_forecast(self, city, days=5):
        """Get weather forecast for upcoming days."""
        url = f"{self.base_url}/forecast?city={city}&days={days}"
        response = self.http_client.get(
            url, headers={"Authorization": f"Bearer {self.api_key}"}
        )

        if response.status_code == 200:
            data = response.json()
            return {
                "city": city,
                "days": days,
                "forecast": data["forecast"],
            }
        elif response.status_code == 404:
            raise ValueError(f"City not found: {city}")
        else:
            raise ConnectionError(
                f"API error: {response.status_code}"
            )

    def is_service_available(self):
        """Check if the weather service is available."""
        try:
            url = f"{self.base_url}/health"
            response = self.http_client.get(url)
            return response.status_code == 200
        except Exception:
            return False


class TestWeatherClientSuccess(unittest.TestCase):
    """Test successful API responses (status 200)."""

    def setUp(self):
        self.mock_http = Mock()
        self.client = WeatherClient(self.mock_http, api_key="abc123")

    def test_get_current_weather(self):
        """Test a successful weather request."""
        mock_response = Mock()
        mock_response.status_code = 200
        mock_response.json.return_value = {
            "main": {"temp": 22, "humidity": 65},
            "weather": {"description": "Partly cloudy"},
        }
        self.mock_http.get.return_value = mock_response

        result = self.client.get_current_weather("Istanbul")

        self.assertEqual(result["city"], "Istanbul")
        self.assertEqual(result["temperature"], 22)
        self.assertEqual(result["description"], "Partly cloudy")
        self.assertEqual(result["humidity"], 65)

    def test_get_current_weather_sends_auth_header(self):
        """Verify the API key is sent in the request."""
        mock_response = Mock()
        mock_response.status_code = 200
        mock_response.json.return_value = {
            "main": {"temp": 20, "humidity": 50},
            "weather": {"description": "Clear"},
        }
        self.mock_http.get.return_value = mock_response

        self.client.get_current_weather("London")

        call_args = self.mock_http.get.call_args
        headers = call_args[1]["headers"]
        self.assertEqual(headers["Authorization"], "Bearer abc123")

    def test_get_forecast(self):
        """Test a successful forecast request."""
        mock_response = Mock()
        mock_response.status_code = 200
        mock_response.json.return_value = {
            "forecast": [
                {"day": "Mon", "temp": 20},
                {"day": "Tue", "temp": 22},
                {"day": "Wed", "temp": 19},
            ]
        }
        self.mock_http.get.return_value = mock_response

        result = self.client.get_forecast("Paris", days=3)

        self.assertEqual(result["city"], "Paris")
        self.assertEqual(result["days"], 3)
        self.assertEqual(len(result["forecast"]), 3)


class TestWeatherClientErrors(unittest.TestCase):
    """Test error handling for different HTTP status codes."""

    def setUp(self):
        self.mock_http = Mock()
        self.client = WeatherClient(self.mock_http)

    def test_city_not_found_404(self):
        """404 should raise ValueError."""
        mock_response = Mock()
        mock_response.status_code = 404
        self.mock_http.get.return_value = mock_response

        with self.assertRaises(ValueError) as ctx:
            self.client.get_current_weather("Atlantis")
        self.assertIn("Atlantis", str(ctx.exception))

    def test_server_error_500(self):
        """500 should raise ConnectionError."""
        mock_response = Mock()
        mock_response.status_code = 500
        self.mock_http.get.return_value = mock_response

        with self.assertRaises(ConnectionError):
            self.client.get_current_weather("London")

    def test_forecast_city_not_found(self):
        mock_response = Mock()
        mock_response.status_code = 404
        self.mock_http.get.return_value = mock_response

        with self.assertRaises(ValueError):
            self.client.get_forecast("Atlantis")

    def test_forecast_server_error(self):
        mock_response = Mock()
        mock_response.status_code = 500
        self.mock_http.get.return_value = mock_response

        with self.assertRaises(ConnectionError):
            self.client.get_forecast("London")


class TestWeatherClientHealthCheck(unittest.TestCase):
    """Test the service availability check."""

    def setUp(self):
        self.mock_http = Mock()
        self.client = WeatherClient(self.mock_http)

    def test_service_available(self):
        mock_response = Mock()
        mock_response.status_code = 200
        self.mock_http.get.return_value = mock_response
        self.assertTrue(self.client.is_service_available())

    def test_service_unavailable(self):
        mock_response = Mock()
        mock_response.status_code = 503
        self.mock_http.get.return_value = mock_response
        self.assertFalse(self.client.is_service_available())

    def test_service_connection_error(self):
        self.mock_http.get.side_effect = Exception("Network error")
        self.assertFalse(self.client.is_service_available())


# ============================================================
# SECTION 5: Complete Project 1 — Bank Account System
# ============================================================
#
# This is a complete project demonstrating a real-world system
# with multiple classes, custom exceptions, and 25+ test cases.
#
# Architecture:
#   InsufficientFundsError — Custom exception
#   AccountNotFoundError — Custom exception
#   Account — Single bank account
#   Bank — Manages multiple accounts
# ============================================================


class BankInsufficientFundsError(Exception):
    """Raised when a withdrawal exceeds the account balance."""

    def __init__(self, account_number, amount, balance):
        self.account_number = account_number
        self.amount = amount
        self.balance = balance
        super().__init__(
            f"Account {account_number}: Cannot withdraw "
            f"${amount:.2f}, balance is ${balance:.2f}"
        )


class AccountNotFoundError(Exception):
    """Raised when an account number doesn't exist."""

    def __init__(self, account_number):
        self.account_number = account_number
        super().__init__(
            f"Account {account_number} not found"
        )


class Account:
    """
    A single bank account with balance tracking and history.
    """

    def __init__(self, account_number, owner, initial_balance=0):
        if initial_balance < 0:
            raise ValueError("Initial balance cannot be negative")
        self.account_number = account_number
        self.owner = owner
        self.balance = initial_balance
        self.transactions = []
        self.is_active = True

    def deposit(self, amount):
        """Deposit money into the account."""
        if not self.is_active:
            raise RuntimeError("Account is closed")
        if amount <= 0:
            raise ValueError("Deposit amount must be positive")
        self.balance += amount
        self.transactions.append({
            "type": "deposit",
            "amount": amount,
            "balance_after": self.balance,
        })
        return self.balance

    def withdraw(self, amount):
        """Withdraw money from the account."""
        if not self.is_active:
            raise RuntimeError("Account is closed")
        if amount <= 0:
            raise ValueError("Withdrawal amount must be positive")
        if amount > self.balance:
            raise BankInsufficientFundsError(
                self.account_number, amount, self.balance
            )
        self.balance -= amount
        self.transactions.append({
            "type": "withdrawal",
            "amount": amount,
            "balance_after": self.balance,
        })
        return self.balance

    def get_statement(self, last_n=None):
        """Get transaction history."""
        if last_n is not None:
            return list(self.transactions[-last_n:])
        return list(self.transactions)

    def close(self):
        """Close the account."""
        if self.balance != 0:
            raise RuntimeError(
                "Cannot close account with non-zero balance"
            )
        self.is_active = False

    def __repr__(self):
        status = "active" if self.is_active else "closed"
        return (
            f"Account({self.account_number}, "
            f"{self.owner}, ${self.balance:.2f}, {status})"
        )


class Bank:
    """
    A bank that manages multiple accounts.
    """

    def __init__(self, name):
        self.name = name
        self.accounts = {}
        self._next_account_number = 1001

    def create_account(self, owner, initial_balance=0):
        """Create a new account and return the account number."""
        number = str(self._next_account_number)
        self._next_account_number += 1
        account = Account(number, owner, initial_balance)
        self.accounts[number] = account
        return number

    def get_account(self, account_number):
        """Get an account by number."""
        if account_number not in self.accounts:
            raise AccountNotFoundError(account_number)
        return self.accounts[account_number]

    def transfer(self, from_number, to_number, amount):
        """Transfer money between accounts."""
        from_account = self.get_account(from_number)
        to_account = self.get_account(to_number)

        if from_number == to_number:
            raise ValueError("Cannot transfer to the same account")

        from_account.withdraw(amount)
        to_account.deposit(amount)

        return {
            "from": from_number,
            "to": to_number,
            "amount": amount,
            "from_balance": from_account.balance,
            "to_balance": to_account.balance,
        }

    def total_deposits(self):
        """Get total deposits across all accounts."""
        return sum(a.balance for a in self.accounts.values())

    def close_account(self, account_number):
        """Close an account."""
        account = self.get_account(account_number)
        account.close()
        return True

    def list_accounts(self, active_only=True):
        """List all accounts."""
        accounts = self.accounts.values()
        if active_only:
            accounts = [a for a in accounts if a.is_active]
        return accounts


class TestAccount(unittest.TestCase):
    """Test the Account class — 12 test cases."""

    def setUp(self):
        self.account = Account("1001", "Alice", initial_balance=1000)

    def test_create_account(self):
        self.assertEqual(self.account.owner, "Alice")
        self.assertEqual(self.account.balance, 1000)
        self.assertTrue(self.account.is_active)

    def test_create_account_negative_balance_raises(self):
        with self.assertRaises(ValueError):
            Account("1002", "Bob", initial_balance=-100)

    def test_deposit(self):
        new_balance = self.account.deposit(500)
        self.assertEqual(new_balance, 1500)
        self.assertEqual(self.account.balance, 1500)

    def test_deposit_zero_raises(self):
        with self.assertRaises(ValueError):
            self.account.deposit(0)

    def test_deposit_negative_raises(self):
        with self.assertRaises(ValueError):
            self.account.deposit(-100)

    def test_withdraw(self):
        new_balance = self.account.withdraw(300)
        self.assertEqual(new_balance, 700)

    def test_withdraw_all(self):
        self.account.withdraw(1000)
        self.assertEqual(self.account.balance, 0)

    def test_withdraw_too_much_raises(self):
        with self.assertRaises(BankInsufficientFundsError):
            self.account.withdraw(1500)

    def test_withdraw_zero_raises(self):
        with self.assertRaises(ValueError):
            self.account.withdraw(0)

    def test_transaction_history(self):
        self.account.deposit(100)
        self.account.withdraw(50)
        history = self.account.get_statement()
        self.assertEqual(len(history), 2)
        self.assertEqual(history[0]["type"], "deposit")
        self.assertEqual(history[1]["type"], "withdrawal")

    def test_statement_last_n(self):
        self.account.deposit(100)
        self.account.deposit(200)
        self.account.deposit(300)
        last_two = self.account.get_statement(last_n=2)
        self.assertEqual(len(last_two), 2)
        self.assertEqual(last_two[0]["amount"], 200)

    def test_close_account(self):
        self.account.withdraw(1000)  # Empty the account
        self.account.close()
        self.assertFalse(self.account.is_active)

    def test_close_account_with_balance_raises(self):
        with self.assertRaises(RuntimeError):
            self.account.close()

    def test_deposit_on_closed_account_raises(self):
        self.account.withdraw(1000)
        self.account.close()
        with self.assertRaises(RuntimeError):
            self.account.deposit(100)

    def test_withdraw_on_closed_account_raises(self):
        self.account.withdraw(1000)
        self.account.close()
        with self.assertRaises(RuntimeError):
            self.account.withdraw(50)


class TestBank(unittest.TestCase):
    """Test the Bank class — 13 test cases."""

    def setUp(self):
        self.bank = Bank("Test Bank")
        self.acc1 = self.bank.create_account("Alice", 1000)
        self.acc2 = self.bank.create_account("Bob", 500)

    def test_create_account_returns_number(self):
        number = self.bank.create_account("Carol")
        self.assertIsInstance(number, str)

    def test_create_accounts_unique_numbers(self):
        self.assertNotEqual(self.acc1, self.acc2)

    def test_get_account(self):
        account = self.bank.get_account(self.acc1)
        self.assertEqual(account.owner, "Alice")

    def test_get_nonexistent_account_raises(self):
        with self.assertRaises(AccountNotFoundError):
            self.bank.get_account("9999")

    def test_transfer_success(self):
        result = self.bank.transfer(self.acc1, self.acc2, 200)
        self.assertEqual(result["amount"], 200)
        alice = self.bank.get_account(self.acc1)
        bob = self.bank.get_account(self.acc2)
        self.assertEqual(alice.balance, 800)
        self.assertEqual(bob.balance, 700)

    def test_transfer_insufficient_funds(self):
        with self.assertRaises(BankInsufficientFundsError):
            self.bank.transfer(self.acc1, self.acc2, 5000)

    def test_transfer_to_self_raises(self):
        with self.assertRaises(ValueError):
            self.bank.transfer(self.acc1, self.acc1, 100)

    def test_transfer_nonexistent_from_raises(self):
        with self.assertRaises(AccountNotFoundError):
            self.bank.transfer("9999", self.acc2, 100)

    def test_transfer_nonexistent_to_raises(self):
        with self.assertRaises(AccountNotFoundError):
            self.bank.transfer(self.acc1, "9999", 100)

    def test_total_deposits(self):
        self.assertEqual(self.bank.total_deposits(), 1500)

    def test_total_deposits_after_transfer(self):
        """Transfers don't change total deposits."""
        self.bank.transfer(self.acc1, self.acc2, 300)
        self.assertEqual(self.bank.total_deposits(), 1500)

    def test_close_account(self):
        # Empty the account first
        acc3 = self.bank.create_account("Carol", 0)
        self.bank.close_account(acc3)
        account = self.bank.get_account(acc3)
        self.assertFalse(account.is_active)

    def test_list_accounts(self):
        accounts = self.bank.list_accounts()
        self.assertEqual(len(accounts), 2)


class TestBankIntegration(unittest.TestCase):
    """
    Integration tests for the full bank workflow.
    These simulate real-world user scenarios.
    """

    def test_complete_banking_workflow(self):
        """
        Scenario: Open accounts, make deposits, transfer, close.
        """
        bank = Bank("Integration Bank")

        # Create accounts
        alice_acc = bank.create_account("Alice", 5000)
        bob_acc = bank.create_account("Bob", 1000)

        # Alice deposits more
        alice = bank.get_account(alice_acc)
        alice.deposit(2000)

        # Transfer from Alice to Bob
        bank.transfer(alice_acc, bob_acc, 1500)

        # Verify balances
        self.assertEqual(alice.balance, 5500)
        bob = bank.get_account(bob_acc)
        self.assertEqual(bob.balance, 2500)

        # Bob withdraws everything and closes account
        bob.withdraw(2500)
        bank.close_account(bob_acc)

        # Verify total deposits
        self.assertEqual(bank.total_deposits(), 5500)

        # Verify only Alice's account is active
        active = bank.list_accounts(active_only=True)
        self.assertEqual(len(active), 1)
        self.assertEqual(active[0].owner, "Alice")


# ============================================================
# SECTION 6: Complete Project 2 — Task Manager
# ============================================================
#
# A task management system with:
#   - Task dataclass for clean data modeling
#   - TaskManager for business logic
#   - JSON persistence for saving/loading
#   - 20+ comprehensive test cases
# ============================================================


@dataclass
class Task:
    """
    A task with all necessary attributes.
    Using dataclass for clean, automatic __init__, __eq__, etc.
    """
    title: str
    description: str = ""
    priority: str = "medium"  # low, medium, high
    status: str = "todo"  # todo, in_progress, done
    tags: List[str] = field(default_factory=list)
    task_id: Optional[int] = None

    def to_dict(self):
        """Convert task to a dictionary for JSON serialization."""
        return asdict(self)

    @classmethod
    def from_dict(cls, data):
        """Create a Task from a dictionary."""
        return cls(**data)

    def is_complete(self):
        """Check if the task is done."""
        return self.status == "done"


class TaskManager:
    """
    Manages a collection of tasks with persistence.
    """

    def __init__(self, storage_path=None):
        self.storage_path = storage_path
        self.tasks = []
        self._next_id = 1
        if storage_path and os.path.exists(storage_path):
            self._load()

    def add_task(self, title, description="", priority="medium",
                 tags=None):
        """Add a new task."""
        if not title.strip():
            raise ValueError("Task title cannot be empty")
        if priority not in ("low", "medium", "high"):
            raise ValueError(
                f"Invalid priority: {priority}. "
                f"Must be low, medium, or high"
            )
        task = Task(
            title=title.strip(),
            description=description.strip(),
            priority=priority,
            tags=tags or [],
            task_id=self._next_id,
        )
        self._next_id += 1
        self.tasks.append(task)
        self._save()
        return task

    def get_task(self, task_id):
        """Get a task by ID."""
        for task in self.tasks:
            if task.task_id == task_id:
                return task
        raise KeyError(f"Task {task_id} not found")

    def update_task(self, task_id, **kwargs):
        """Update task attributes."""
        task = self.get_task(task_id)
        allowed = {
            "title", "description", "priority", "status", "tags"
        }
        for key, value in kwargs.items():
            if key not in allowed:
                raise ValueError(f"Cannot update field: {key}")
            setattr(task, key, value)
        self._save()
        return task

    def delete_task(self, task_id):
        """Delete a task."""
        task = self.get_task(task_id)
        self.tasks.remove(task)
        self._save()
        return True

    def list_tasks(self, status=None, priority=None, tag=None):
        """List tasks with optional filters."""
        result = self.tasks
        if status:
            result = [t for t in result if t.status == status]
        if priority:
            result = [t for t in result if t.priority == priority]
        if tag:
            result = [t for t in result if tag in t.tags]
        return result

    def complete_task(self, task_id):
        """Mark a task as done."""
        return self.update_task(task_id, status="done")

    def start_task(self, task_id):
        """Mark a task as in progress."""
        return self.update_task(task_id, status="in_progress")

    def get_summary(self):
        """Get a summary of task counts by status."""
        summary = {"todo": 0, "in_progress": 0, "done": 0}
        for task in self.tasks:
            summary[task.status] += 1
        summary["total"] = len(self.tasks)
        return summary

    def search_tasks(self, query):
        """Search tasks by title or description."""
        query_lower = query.lower()
        return [
            t for t in self.tasks
            if query_lower in t.title.lower()
            or query_lower in t.description.lower()
        ]

    def _save(self):
        """Save tasks to file."""
        if self.storage_path:
            data = {
                "next_id": self._next_id,
                "tasks": [t.to_dict() for t in self.tasks],
            }
            with open(self.storage_path, 'w') as f:
                json.dump(data, f, indent=2)

    def _load(self):
        """Load tasks from file."""
        if self.storage_path and os.path.exists(self.storage_path):
            with open(self.storage_path, 'r') as f:
                data = json.load(f)
            self._next_id = data["next_id"]
            self.tasks = [
                Task.from_dict(t) for t in data["tasks"]
            ]


class TestTask(unittest.TestCase):
    """Test the Task dataclass."""

    def test_create_task(self):
        task = Task(title="Test task")
        self.assertEqual(task.title, "Test task")
        self.assertEqual(task.status, "todo")
        self.assertEqual(task.priority, "medium")

    def test_task_with_all_fields(self):
        task = Task(
            title="Full task",
            description="Detailed description",
            priority="high",
            status="in_progress",
            tags=["urgent", "bug"],
            task_id=42,
        )
        self.assertEqual(task.priority, "high")
        self.assertEqual(len(task.tags), 2)

    def test_to_dict(self):
        task = Task(title="Test", task_id=1)
        d = task.to_dict()
        self.assertIsInstance(d, dict)
        self.assertEqual(d["title"], "Test")
        self.assertEqual(d["task_id"], 1)

    def test_from_dict(self):
        data = {
            "title": "From dict",
            "description": "",
            "priority": "low",
            "status": "todo",
            "tags": ["test"],
            "task_id": 5,
        }
        task = Task.from_dict(data)
        self.assertEqual(task.title, "From dict")
        self.assertEqual(task.task_id, 5)

    def test_round_trip(self):
        """to_dict -> from_dict should give the same task."""
        original = Task(
            title="Round trip",
            description="Testing",
            priority="high",
            tags=["a", "b"],
            task_id=10,
        )
        restored = Task.from_dict(original.to_dict())
        self.assertEqual(original, restored)

    def test_is_complete(self):
        task = Task(title="Test", status="done")
        self.assertTrue(task.is_complete())

    def test_is_not_complete(self):
        task = Task(title="Test", status="todo")
        self.assertFalse(task.is_complete())


class TestTaskManagerBasic(unittest.TestCase):
    """Test basic TaskManager operations."""

    def setUp(self):
        self.manager = TaskManager()  # No persistence

    def test_add_task(self):
        task = self.manager.add_task("Write code")
        self.assertEqual(task.title, "Write code")
        self.assertIsNotNone(task.task_id)

    def test_add_task_with_priority(self):
        task = self.manager.add_task("Fix bug", priority="high")
        self.assertEqual(task.priority, "high")

    def test_add_task_with_tags(self):
        task = self.manager.add_task(
            "Update docs", tags=["docs", "sprint-3"]
        )
        self.assertEqual(len(task.tags), 2)

    def test_add_empty_title_raises(self):
        with self.assertRaises(ValueError):
            self.manager.add_task("")

    def test_add_invalid_priority_raises(self):
        with self.assertRaises(ValueError):
            self.manager.add_task("Task", priority="critical")

    def test_get_task(self):
        added = self.manager.add_task("Find me")
        found = self.manager.get_task(added.task_id)
        self.assertEqual(found.title, "Find me")

    def test_get_nonexistent_task_raises(self):
        with self.assertRaises(KeyError):
            self.manager.get_task(9999)

    def test_delete_task(self):
        task = self.manager.add_task("Delete me")
        self.manager.delete_task(task.task_id)
        with self.assertRaises(KeyError):
            self.manager.get_task(task.task_id)


class TestTaskManagerUpdate(unittest.TestCase):
    """Test task update operations."""

    def setUp(self):
        self.manager = TaskManager()
        self.task = self.manager.add_task(
            "Original title", description="Original desc"
        )

    def test_update_title(self):
        self.manager.update_task(
            self.task.task_id, title="New title"
        )
        updated = self.manager.get_task(self.task.task_id)
        self.assertEqual(updated.title, "New title")

    def test_update_status(self):
        self.manager.update_task(
            self.task.task_id, status="in_progress"
        )
        updated = self.manager.get_task(self.task.task_id)
        self.assertEqual(updated.status, "in_progress")

    def test_update_invalid_field_raises(self):
        with self.assertRaises(ValueError):
            self.manager.update_task(
                self.task.task_id, invalid_field="x"
            )

    def test_complete_task(self):
        self.manager.complete_task(self.task.task_id)
        task = self.manager.get_task(self.task.task_id)
        self.assertTrue(task.is_complete())

    def test_start_task(self):
        self.manager.start_task(self.task.task_id)
        task = self.manager.get_task(self.task.task_id)
        self.assertEqual(task.status, "in_progress")


class TestTaskManagerFiltering(unittest.TestCase):
    """Test task filtering and search operations."""

    def setUp(self):
        self.manager = TaskManager()
        self.manager.add_task(
            "Write tests", priority="high", tags=["code"]
        )
        self.manager.add_task(
            "Fix bug", priority="high", tags=["code", "bug"]
        )
        self.manager.add_task(
            "Update docs", priority="low", tags=["docs"]
        )
        task4 = self.manager.add_task(
            "Review PR", priority="medium", tags=["code"]
        )
        self.manager.complete_task(task4.task_id)

    def test_list_all_tasks(self):
        tasks = self.manager.list_tasks()
        self.assertEqual(len(tasks), 4)

    def test_filter_by_status(self):
        done = self.manager.list_tasks(status="done")
        self.assertEqual(len(done), 1)
        self.assertEqual(done[0].title, "Review PR")

    def test_filter_by_priority(self):
        high = self.manager.list_tasks(priority="high")
        self.assertEqual(len(high), 2)

    def test_filter_by_tag(self):
        code_tasks = self.manager.list_tasks(tag="code")
        self.assertEqual(len(code_tasks), 3)

    def test_filter_combined(self):
        """Filter by multiple criteria at once."""
        high_todo = self.manager.list_tasks(
            status="todo", priority="high"
        )
        self.assertEqual(len(high_todo), 2)

    def test_search_by_title(self):
        results = self.manager.search_tasks("bug")
        self.assertEqual(len(results), 1)
        self.assertEqual(results[0].title, "Fix bug")

    def test_search_case_insensitive(self):
        results = self.manager.search_tasks("WRITE")
        self.assertEqual(len(results), 1)

    def test_search_no_results(self):
        results = self.manager.search_tasks("nonexistent")
        self.assertEqual(len(results), 0)

    def test_get_summary(self):
        summary = self.manager.get_summary()
        self.assertEqual(summary["total"], 4)
        self.assertEqual(summary["todo"], 3)
        self.assertEqual(summary["done"], 1)
        self.assertEqual(summary["in_progress"], 0)


class TestTaskManagerPersistence(unittest.TestCase):
    """Test JSON persistence for the TaskManager."""

    def setUp(self):
        self.temp_fd, self.temp_path = tempfile.mkstemp(
            suffix=".json"
        )
        os.close(self.temp_fd)
        os.unlink(self.temp_path)

    def tearDown(self):
        if os.path.exists(self.temp_path):
            os.unlink(self.temp_path)

    def test_save_and_load(self):
        """Tasks should persist across manager instances."""
        # Create tasks and save
        manager1 = TaskManager(self.temp_path)
        manager1.add_task("Task 1", priority="high")
        manager1.add_task("Task 2", tags=["important"])

        # Load in a new manager
        manager2 = TaskManager(self.temp_path)
        tasks = manager2.list_tasks()
        self.assertEqual(len(tasks), 2)
        self.assertEqual(tasks[0].title, "Task 1")
        self.assertEqual(tasks[0].priority, "high")
        self.assertEqual(tasks[1].tags, ["important"])

    def test_persist_completed_status(self):
        """Completed status should survive save/load."""
        manager1 = TaskManager(self.temp_path)
        task = manager1.add_task("Complete me")
        manager1.complete_task(task.task_id)

        manager2 = TaskManager(self.temp_path)
        loaded_task = manager2.get_task(task.task_id)
        self.assertTrue(loaded_task.is_complete())

    def test_persist_deletion(self):
        """Deletions should survive save/load."""
        manager1 = TaskManager(self.temp_path)
        manager1.add_task("Keep me")
        task2 = manager1.add_task("Delete me")
        manager1.delete_task(task2.task_id)

        manager2 = TaskManager(self.temp_path)
        self.assertEqual(len(manager2.list_tasks()), 1)
        self.assertEqual(manager2.list_tasks()[0].title, "Keep me")

    def test_id_continuity_across_loads(self):
        """IDs should continue from where they left off."""
        manager1 = TaskManager(self.temp_path)
        manager1.add_task("Task 1")  # ID 1
        manager1.add_task("Task 2")  # ID 2

        manager2 = TaskManager(self.temp_path)
        task3 = manager2.add_task("Task 3")  # Should be ID 3
        self.assertEqual(task3.task_id, 3)

    def test_no_file_starts_empty(self):
        """Manager with nonexistent file should start empty."""
        manager = TaskManager(self.temp_path)
        self.assertEqual(len(manager.list_tasks()), 0)


class TestTaskManagerIntegration(unittest.TestCase):
    """Integration tests simulating real usage workflows."""

    def setUp(self):
        self.temp_fd, self.temp_path = tempfile.mkstemp(
            suffix=".json"
        )
        os.close(self.temp_fd)
        os.unlink(self.temp_path)

    def tearDown(self):
        if os.path.exists(self.temp_path):
            os.unlink(self.temp_path)

    def test_sprint_workflow(self):
        """
        Simulate a sprint workflow:
        1. Create tasks for a sprint
        2. Start working on some
        3. Complete some
        4. Check summary
        """
        manager = TaskManager(self.temp_path)

        # Sprint planning — create tasks
        t1 = manager.add_task(
            "Design API", priority="high", tags=["backend"]
        )
        manager.add_task(
            "Write tests", priority="high", tags=["testing"]
        )
        manager.add_task(
            "Update docs", priority="low", tags=["docs"]
        )
        t4 = manager.add_task(
            "Fix login bug", priority="high", tags=["bug"]
        )

        # Start working
        manager.start_task(t1.task_id)
        manager.start_task(t4.task_id)

        # Complete some tasks
        manager.complete_task(t4.task_id)

        # Check summary
        summary = manager.get_summary()
        self.assertEqual(summary["total"], 4)
        self.assertEqual(summary["todo"], 2)
        self.assertEqual(summary["in_progress"], 1)
        self.assertEqual(summary["done"], 1)

        # Filter high priority tasks still to do
        high_todo = manager.list_tasks(
            status="todo", priority="high"
        )
        self.assertEqual(len(high_todo), 1)
        self.assertEqual(high_todo[0].title, "Write tests")

        # Verify persistence
        manager2 = TaskManager(self.temp_path)
        summary2 = manager2.get_summary()
        self.assertEqual(summary2, summary)


# ============================================================
# SECTION 7: Test Report and Summary
# ============================================================
#
# Congratulations on making it through this comprehensive
# testing lesson! Here's what we covered:
#
# 1. INTEGRATION TESTING
#    - The difference between unit and integration tests
#    - The orchestra analogy
#    - When and why to use integration tests
#
# 2. DATABASE TESTING
#    - SQLite in-memory databases for testing
#    - CRUD operation testing
#    - Testing the full data lifecycle
#
# 3. FILE-BASED TESTING
#    - Using tempfile for safe file testing
#    - CSV and JSON round-trip testing
#    - Testing persistence across app restarts
#
# 4. API CLIENT TESTING
#    - Mocking HTTP clients
#    - Testing success and error responses
#    - Testing different status codes (200, 404, 500)
#
# 5. BANK ACCOUNT SYSTEM (25+ tests)
#    - Custom exceptions
#    - Account and Bank classes
#    - Transfer logic with validation
#    - Full workflow integration test
#
# 6. TASK MANAGER (20+ tests)
#    - Dataclass for data modeling
#    - Filtering and searching
#    - JSON persistence
#    - Sprint workflow simulation
#
# Key Takeaways:
#   - Integration tests catch bugs that unit tests miss
#   - Use in-memory databases and temp files for isolation
#   - Mock external services (APIs, networks)
#   - Test complete workflows, not just individual operations
#   - Clean up after your tests (tearDown)
# ============================================================


# ============================================================
# EXERCISES
# ============================================================
#
# Exercise 1: Library Management System
# ---------------------------------------
# Create a Book class and Library class using SQLite.
# Test: add book, checkout, return, search, overdue books.
# Write at least 15 test cases.
#
# Exercise 2: Contact Manager with File Persistence
# ---------------------------------------------------
# Create a Contact dataclass and ContactManager that saves
# contacts to a JSON file. Support add, edit, delete, search
# by name, and filter by group. Test with tempfile.
#
# Exercise 3: Enhanced Weather Client
# ------------------------------------
# Extend the WeatherClient to support:
#   - Caching (don't call API if data is less than 5 min old)
#   - Rate limiting (max 10 calls per minute)
#   - Retry on 503 (up to 3 times)
# Write mock-based tests for each feature.
#
# Exercise 4: E-Commerce Order System
# ------------------------------------
# Create Product, Cart, and Order classes.
# Test: add to cart, apply coupon, calculate tax,
# place order, cancel order. Use integration tests
# to verify the full purchase workflow.
#
# Exercise 5: Student Grade Tracker
# -----------------------------------
# Build a system with Student, Course, and GradeBook classes.
# Use SQLite for persistence. Test:
#   - Add students and courses
#   - Record grades
#   - Calculate GPA
#   - Generate report cards
#   - Handle edge cases (no grades, duplicate enrollment)
# ============================================================


# ============================================================
# RUN ALL TESTS
# ============================================================
if __name__ == "__main__":
    unittest.main(verbosity=2)
