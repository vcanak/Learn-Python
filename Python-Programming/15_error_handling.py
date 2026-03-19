"""
===============================================================================
                  PYTHON COURSE - 16: ERROR HANDLING
===============================================================================

This lesson covers everything you need to know about handling errors and
exceptions in Python. Proper error handling is what separates fragile,
crash-prone programs from robust, professional software.

Topics Covered:
    1. What are Exceptions?
    2. Common Built-in Exceptions
    3. try / except
    4. try / except / else
    5. try / except / finally
    6. Raising Exceptions
    7. Custom Exceptions
    8. Best Practices
    9. Context Managers and Exception Safety
   10. Exercises

All examples are safe to run and produce no real errors.
===============================================================================
"""

# =============================================================================
# IMPORTS
# =============================================================================
import contextlib
import math
import os
import sys

# =============================================================================
# SECTION 1: WHAT ARE EXCEPTIONS?
# =============================================================================
print("=" * 70)
print("SECTION 1: WHAT ARE EXCEPTIONS?")
print("=" * 70)

# Real-world analogy: A RECIPE
#
# You're following a recipe for a cake. The recipe says:
#   "Add 2 cups of sugar."
# But you only have 1 cup. What do you do?
#
# Option A: Throw the entire cookbook in the trash. (Program crashes)
# Option B: Use 1 cup of sugar and make a note. (Handle the exception)
# Option C: Check if you have sugar BEFORE starting. (Prevention)
#
# Exception handling is Option B — gracefully dealing with problems
# instead of letting the whole program crash.

# ERRORS vs EXCEPTIONS:
#
# ERRORS (SyntaxError):
#   - Problems in your code's STRUCTURE
#   - Caught BEFORE the program runs
#   - Like a grammatical error in a sentence — you can't even read it
#   - Example: missing colon, mismatched parentheses
#
# EXCEPTIONS:
#   - Problems that occur DURING execution
#   - The code is syntactically correct but something goes wrong
#   - Like following correct directions but the bridge is out
#   - Examples: dividing by zero, file not found, invalid input

# What happens when an exception is NOT caught?
print("\n--- What happens without exception handling? ---")
print("""
If you run this code:
    result = 10 / 0

Python would display a TRACEBACK:
    Traceback (most recent call last):
      File "example.py", line 1, in <module>
        result = 10 / 0
    ZeroDivisionError: division by zero

And the program STOPS immediately. Everything after that line is lost.
""")

# Reading tracebacks:
print("--- How to read a traceback ---")
print("""
Read tracebacks BOTTOM-UP:

    Traceback (most recent call last):
      File "main.py", line 10, in <module>       <-- 3. Started here
        result = calculate(x, y)
      File "math_utils.py", line 5, in calculate  <-- 2. Called this
        return divide(a, b)
      File "math_utils.py", line 2, in divide      <-- 1. Error here
        return a / b
    ZeroDivisionError: division by zero            <-- THE ACTUAL ERROR

Step 1: Read the LAST line — that's the actual error type and message.
Step 2: Read upward to see the CHAIN of function calls.
Step 3: The topmost entry is where your code first called something.
""")

# Quick demonstration (safely caught)
print("--- Demonstration of a caught exception ---")
try:
    result = 10 / 0
except ZeroDivisionError as e:
    print(f"  Caught: {type(e).__name__}: {e}")
    print("  Program continues normally after handling!\n")


# =============================================================================
# SECTION 2: COMMON BUILT-IN EXCEPTIONS
# =============================================================================
print("=" * 70)
print("SECTION 2: COMMON BUILT-IN EXCEPTIONS")
print("=" * 70)

# Python has dozens of built-in exceptions. Here are the most common ones.
# Think of them as specific warning labels — each tells you EXACTLY
# what went wrong.

# --- 2.1: NameError ---
print("\n--- 2.1: NameError (variable not defined) ---")
# Like looking for a book on your shelf that you never bought.
try:
    print(undefined_variable)  # noqa: F821
except NameError as e:
    print(f"  NameError: {e}")
    print("  Cause: Using a variable that hasn't been created yet.")

# --- 2.2: TypeError ---
print("\n--- 2.2: TypeError (wrong type for operation) ---")
# Like trying to multiply apples by oranges.
try:
    result = "hello" + 42
except TypeError as e:
    print(f"  TypeError: {e}")
    print("  Cause: Trying to add a string and an integer.")

try:
    result = len(42)
except TypeError as e:
    print(f"  TypeError: {e}")
    print("  Cause: len() doesn't work on integers.")

# --- 2.3: ValueError ---
print("\n--- 2.3: ValueError (right type, wrong value) ---")
# Like trying to fit a square peg in a round hole — same material,
# wrong shape.
try:
    number = int("hello")
except ValueError as e:
    print(f"  ValueError: {e}")
    print("  Cause: 'hello' is a string but not a valid integer.")

try:
    number = int("3.14")
except ValueError as e:
    print(f"  ValueError: {e}")
    print("  Cause: '3.14' is a float string, not an integer string.")
    print("  Fix: Use float('3.14') or int(float('3.14'))")

# --- 2.4: IndexError ---
print("\n--- 2.4: IndexError (list index out of range) ---")
# Like reaching for shelf #10 when you only have 3 shelves.
try:
    my_list = [10, 20, 30]
    value = my_list[5]
except IndexError as e:
    print(f"  IndexError: {e}")
    print("  Cause: List has 3 items (indices 0-2), but we asked for 5.")

try:
    empty_list = []
    value = empty_list[0]
except IndexError as e:
    print(f"  IndexError: {e}")
    print("  Cause: Can't get item from an empty list.")

# --- 2.5: KeyError ---
print("\n--- 2.5: KeyError (dict key not found) ---")
# Like looking up a word in the dictionary that doesn't exist.
try:
    person = {"name": "Alice", "age": 25}
    phone = person["phone"]
except KeyError as e:
    print(f"  KeyError: {e}")
    print("  Cause: 'phone' key doesn't exist in the dictionary.")
    print("  Fix: Use person.get('phone', 'N/A') for safe access.")

# --- 2.6: ZeroDivisionError ---
print("\n--- 2.6: ZeroDivisionError ---")
# Like asking "How many times does 0 fit into 10?" — it's undefined.
try:
    result = 100 / 0
except ZeroDivisionError as e:
    print(f"  ZeroDivisionError: {e}")
    print("  Cause: Division by zero is mathematically undefined.")

try:
    result = 100 % 0  # Modulo by zero is also an error
except ZeroDivisionError as e:
    print(f"  ZeroDivisionError: {e}")
    print("  Cause: Modulo by zero is also undefined.")

# --- 2.7: FileNotFoundError ---
print("\n--- 2.7: FileNotFoundError ---")
# Like trying to open a door to a room that doesn't exist.
try:
    with open("/this/file/does/not/exist.txt") as f:
        content = f.read()
except FileNotFoundError as e:
    print(f"  FileNotFoundError: {e}")
    print("  Cause: The specified file path doesn't exist.")

# --- 2.8: AttributeError ---
print("\n--- 2.8: AttributeError ---")
# Like asking a fish to climb a tree — it doesn't have that ability.
try:
    number = 42
    number.append(10)
except AttributeError as e:
    print(f"  AttributeError: {e}")
    print("  Cause: Integers don't have an 'append' method.")

try:
    text = "hello"
    text.push("!")
except AttributeError as e:
    print(f"  AttributeError: {e}")
    print("  Cause: Strings don't have a 'push' method.")

# --- 2.9: ImportError / ModuleNotFoundError ---
print("\n--- 2.9: ImportError / ModuleNotFoundError ---")
# Like trying to use a tool that isn't in your toolbox.
try:
    import nonexistent_module_xyz  # noqa: F401
except ModuleNotFoundError as e:
    print(f"  ModuleNotFoundError: {e}")
    print("  Cause: The module is not installed or doesn't exist.")

# --- 2.10: OverflowError ---
print("\n--- 2.10: OverflowError ---")
# Like trying to fit an ocean into a cup.
try:
    result = math.exp(1000)
except OverflowError as e:
    print(f"  OverflowError: {e}")
    print("  Cause: The result is too large to represent as a float.")

print()


# =============================================================================
# SECTION 3: try / except
# =============================================================================
print("=" * 70)
print("SECTION 3: try / except")
print("=" * 70)

# The try/except block is your safety net.
# Think of it like a safety net under a trapeze artist:
#   - The "try" block is the performance (risky code)
#   - The "except" block is the safety net (what to do if something fails)

# --- Example 3.1: Basic try/except ---
print("\n--- Example 3.1: Basic try/except ---")


def safe_divide(a, b):
    """Divide a by b, handling division by zero."""
    try:
        result = a / b
        print(f"  {a} / {b} = {result}")
        return result
    except ZeroDivisionError:
        print(f"  Cannot divide {a} by zero!")
        return None


safe_divide(10, 3)
safe_divide(10, 0)
safe_divide(100, 4)

# --- Example 3.2: Catching SPECIFIC exceptions ---
print("\n--- Example 3.2: Catching specific exceptions ---")

# RULE: ALWAYS catch specific exceptions, never bare 'except:'!


def parse_number(text):
    """Convert text to a number safely."""
    try:
        return int(text)
    except ValueError:
        print(f"  '{text}' is not a valid integer")
        return None


print(f"  parse_number('42') = {parse_number('42')}")
print(f"  parse_number('abc') = {parse_number('abc')}")
print(f"  parse_number('3.14') = {parse_number('3.14')}")

# --- Example 3.3: Catching multiple exception types ---
print("\n--- Example 3.3: Multiple exception types ---")


def get_item(collection, index):
    """Get an item from any collection by index, safely."""
    try:
        return collection[index]
    except (IndexError, KeyError, TypeError) as e:
        print(f"  Error accessing index/key {index!r}: "
              f"{type(e).__name__}: {e}")
        return None


# Works with lists (IndexError)
print(f"  List[1]: {get_item([10, 20, 30], 1)}")
print(f"  List[9]: {get_item([10, 20, 30], 9)}")

# Works with dicts (KeyError)
print(f"  Dict['a']: {get_item({'a': 1, 'b': 2}, 'a')}")
print(f"  Dict['z']: {get_item({'a': 1, 'b': 2}, 'z')}")

# Works with None (TypeError)
print(f"  None[0]: {get_item(None, 0)}")

# --- Example 3.4: Multiple except blocks (most specific first!) ---
print("\n--- Example 3.4: Multiple except blocks ---")


def process_data(data, key, index):
    """Access nested data with multiple possible failure points."""
    try:
        value = data[key][index]
        result = 100 / value
        return result
    except KeyError:
        print(f"  Key '{key}' not found in data")
    except IndexError:
        print(f"  Index {index} out of range")
    except ZeroDivisionError:
        print(f"  Value at [{key}][{index}] is zero, can't divide")
    except TypeError as e:
        print(f"  Type error: {e}")
    return None


data = {"scores": [90, 0, 75], "names": ["Alice", "Bob"]}

print(f"  scores[0]: {process_data(data, 'scores', 0)}")
print(f"  scores[1]: {process_data(data, 'scores', 1)}")  # zero
print(f"  scores[9]: {process_data(data, 'scores', 9)}")  # out of range
print(f"  grades[0]: {process_data(data, 'grades', 0)}")  # no key

# --- Example 3.5: The 'as' keyword — accessing the error object ---
print("\n--- Example 3.5: Using 'as' to get error details ---")

test_values = ["42", "hello", "3.14", "", "99999999999999999999999"]
for val in test_values:
    try:
        number = int(val)
        print(f"  '{val}' -> {number}")
    except ValueError as e:
        # 'e' contains the full error message
        print(f"  '{val}' -> FAILED: {e}")

# --- Example 3.6: WHY bare 'except:' is DANGEROUS ---
print("\n--- Example 3.6: Why bare 'except:' is dangerous ---")

# NEVER do this:
#   try:
#       something()
#   except:          # <-- catches EVERYTHING, even Ctrl+C!
#       pass
#
# A bare 'except:' catches ALL exceptions, including:
#   - SystemExit (sys.exit() won't work!)
#   - KeyboardInterrupt (Ctrl+C won't work — program becomes unkillable!)
#   - GeneratorExit
#   - MemoryError (program should crash, not silently continue!)
#
# It's like putting a lock on the emergency exit door.
# If there's a fire (critical error), people can't escape!

# The CORRECT way, if you must catch broadly:
print("  WRONG: except:           (catches EVERYTHING)")
print("  RIGHT: except Exception: (catches normal errors only)")
print("  BEST:  except ValueError: (catches only what you expect)")

# Demonstration of the difference:
print("\n  Demonstration:")

caught_types = []
for exc_class in [ValueError, TypeError, KeyboardInterrupt]:
    try:
        raise exc_class("test")
    except Exception:
        caught_types.append(f"    except Exception caught: "
                            f"{exc_class.__name__}")
    except BaseException:
        caught_types.append(f"    except Exception MISSED: "
                            f"{exc_class.__name__} "
                            f"(only BaseException caught it)")

for msg in caught_types:
    print(msg)

print()


# =============================================================================
# SECTION 4: try / except / else
# =============================================================================
print("=" * 70)
print("SECTION 4: try / except / else")
print("=" * 70)

# The 'else' block runs ONLY if no exception occurred.
#
# Think of it like a cooking competition:
#   try:     Attempt to cook the dish (risky part)
#   except:  Handle it if something burns (error handling)
#   else:    Serve the dish to judges (only if cooking succeeded)
#
# WHY use else? To keep the 'try' block SMALL.
# Only put the RISKY code in try. Put the success code in else.

# --- Example 4.1: Basic else usage ---
print("\n--- Example 4.1: Basic else ---")


def divide_and_report(a, b):
    """Divide and show the result, using else for success path."""
    try:
        result = a / b
    except ZeroDivisionError:
        print(f"  {a} / {b} -> ERROR: Division by zero!")
    else:
        # This runs ONLY if no exception occurred in 'try'
        print(f"  {a} / {b} = {result:.2f} (success!)")
        return result
    return None


divide_and_report(10, 3)
divide_and_report(10, 0)
divide_and_report(100, 7)

# --- Example 4.2: Why else is better than putting code in try ---
print("\n--- Example 4.2: else keeps try blocks small ---")

# BAD: Too much code in try block
print("  BAD pattern (too much in try):")
numbers_text = ["10", "20", "abc", "30"]
total_bad = 0
for text in numbers_text:
    try:
        num = int(text)
        # These lines shouldn't be in try — they're not risky!
        total_bad += num
        percentage = num / sum(int(t) for t in numbers_text if t.isdigit())
        print(f"    {text} -> {num} ({percentage:.1%})")
    except ValueError:
        print(f"    {text} -> skipped (not a number)")

# GOOD: Only risky code in try, success logic in else
print("\n  GOOD pattern (risky code in try, success in else):")
total_good = 0
valid_sum = sum(int(t) for t in numbers_text if t.isdigit())
for text in numbers_text:
    try:
        num = int(text)  # Only the risky line
    except ValueError:
        print(f"    {text} -> skipped (not a number)")
    else:
        total_good += num
        percentage = num / valid_sum
        print(f"    {text} -> {num} ({percentage:.1%})")

# --- Example 4.3: else with file operations ---
print("\n--- Example 4.3: else with file operations ---")

import tempfile  # noqa: E402

temp_file = os.path.join(tempfile.gettempdir(), "test_else.txt")
with open(temp_file, 'w') as f:
    f.write("42\n")

for filepath in [temp_file, "/nonexistent_file.txt"]:
    try:
        with open(filepath, 'r') as f:
            content = f.read().strip()
    except FileNotFoundError:
        print(f"  File not found: {filepath}")
    else:
        value = int(content)
        print(f"  Read value {value} from {os.path.basename(filepath)}")
        print(f"  Doubled: {value * 2}")

# Clean up
os.remove(temp_file)

print()


# =============================================================================
# SECTION 5: try / except / finally
# =============================================================================
print("=" * 70)
print("SECTION 5: try / except / finally")
print("=" * 70)

# The 'finally' block ALWAYS runs, no matter what.
# Exception or not. Return statement or not. It ALWAYS executes.
#
# Think of it like a hotel checkout:
#   try:     Enjoy your hotel stay (might have problems)
#   except:  Complain to management if something went wrong
#   finally: You ALWAYS have to check out and return the key!
#            Even if there was a fire alarm!

# --- Example 5.1: Basic finally ---
print("\n--- Example 5.1: Basic finally ---")


def demonstrate_finally(x):
    """Show that finally always runs."""
    print(f"  Testing with x={x}:")
    try:
        result = 10 / x
        print(f"    try: result = {result}")
    except ZeroDivisionError:
        print("    except: caught division by zero")
    finally:
        print("    finally: this ALWAYS runs!")
    print()


demonstrate_finally(2)
demonstrate_finally(0)

# --- Example 5.2: finally runs even with return! ---
print("--- Example 5.2: finally runs even with return ---")


def tricky_function(x):
    """Demonstrate that finally runs even when there's a return."""
    try:
        if x > 0:
            print(f"    Returning {x} from try block...")
            return x
        else:
            raise ValueError("Negative!")
    except ValueError:
        print("    Returning -1 from except block...")
        return -1
    finally:
        # This runs EVEN THOUGH we already returned!
        print("    finally: I still run! (after return!)")


print("  Call with 5:")
result = tricky_function(5)
print(f"  Got: {result}")

print("  Call with -3:")
result = tricky_function(-3)
print(f"  Got: {result}")

# --- Example 5.3: Cleanup with finally ---
print("\n--- Example 5.3: Resource cleanup ---")


class DatabaseConnection:
    """Simulated database connection to demonstrate cleanup."""

    def __init__(self, name):
        self.name = name
        self.connected = False

    def connect(self):
        self.connected = True
        print(f"    Connected to database '{self.name}'")

    def query(self, sql):
        if not self.connected:
            raise RuntimeError("Not connected!")
        if "DROP" in sql.upper():
            raise PermissionError("DROP not allowed!")
        print(f"    Executed: {sql}")
        return [{"id": 1, "name": "Alice"}]

    def disconnect(self):
        self.connected = False
        print(f"    Disconnected from '{self.name}'")


db = DatabaseConnection("users_db")
db.connect()
try:
    results = db.query("SELECT * FROM users")
    print(f"    Results: {results}")
    # This will raise PermissionError
    db.query("DROP TABLE users")
except PermissionError as e:
    print(f"    Permission denied: {e}")
finally:
    # ALWAYS disconnect, even if there was an error
    db.disconnect()

# --- Example 5.4: The full try/except/else/finally ---
print("\n--- Example 5.4: Complete structure ---")


def full_example(value):
    """Demonstrate try/except/else/finally together."""
    print(f"  Input: {value!r}")
    try:
        number = int(value)
    except ValueError:
        print("    except: not a valid number")
    except TypeError:
        print("    except: wrong type (None, list, etc.)")
    else:
        print(f"    else: successfully parsed {number}")
    finally:
        print("    finally: cleanup complete")
    print()


full_example("42")
full_example("hello")
full_example(None)

# Order of execution:
# 1. try block runs
# 2. If exception -> except runs; if no exception -> else runs
# 3. finally ALWAYS runs last

print()


# =============================================================================
# SECTION 6: RAISING EXCEPTIONS
# =============================================================================
print("=" * 70)
print("SECTION 6: RAISING EXCEPTIONS")
print("=" * 70)

# Sometimes YOU are the one who needs to signal an error.
# Think of it like a security guard at a building:
#   - Someone shows a valid ID -> let them in
#   - Someone shows an expired ID -> RAISE an alarm!

# --- Example 6.1: Basic raise ---
print("\n--- Example 6.1: Basic raise ---")


def set_age(age):
    """Set a person's age with validation."""
    if not isinstance(age, int):
        raise TypeError(f"Age must be an integer, got {type(age).__name__}")
    if age < 0:
        raise ValueError(f"Age cannot be negative, got {age}")
    if age > 150:
        raise ValueError(f"Age cannot exceed 150, got {age}")
    print(f"  Age set to {age}")
    return age


# Test with valid and invalid values
test_ages = [25, -5, 200, "thirty"]
for age in test_ages:
    try:
        set_age(age)
    except (TypeError, ValueError) as e:
        print(f"  Error setting age to {age!r}: {e}")

# --- Example 6.2: Validating function inputs ---
print("\n--- Example 6.2: Input validation ---")


def calculate_bmi(weight_kg, height_m):
    """
    Calculate BMI with proper input validation.

    Args:
        weight_kg: Weight in kilograms (positive number)
        height_m: Height in meters (positive number)

    Returns:
        BMI as a float

    Raises:
        TypeError: If inputs are not numbers
        ValueError: If inputs are not positive
    """
    if not isinstance(weight_kg, (int, float)):
        raise TypeError("Weight must be a number")
    if not isinstance(height_m, (int, float)):
        raise TypeError("Height must be a number")
    if weight_kg <= 0:
        raise ValueError(f"Weight must be positive, got {weight_kg}")
    if height_m <= 0:
        raise ValueError(f"Height must be positive, got {height_m}")

    bmi = weight_kg / (height_m ** 2)
    return round(bmi, 1)


test_cases = [
    (70, 1.75),    # Normal
    (-70, 1.75),   # Negative weight
    (70, 0),       # Zero height
    ("70", 1.75),  # String weight
]

for weight, height in test_cases:
    try:
        bmi = calculate_bmi(weight, height)
        print(f"  BMI({weight}, {height}) = {bmi}")
    except (TypeError, ValueError) as e:
        print(f"  BMI({weight!r}, {height!r}) -> Error: {e}")

# --- Example 6.3: Re-raising exceptions ---
print("\n--- Example 6.3: Re-raising (raise with no argument) ---")

# Sometimes you want to catch an exception, log it, then let it
# propagate upward. Use 'raise' with no argument inside except.


def process_transaction(amount):
    """Process a transaction, logging errors before re-raising."""
    try:
        if amount <= 0:
            raise ValueError(f"Invalid amount: {amount}")
        print(f"  Processed transaction: ${amount:.2f}")
    except ValueError:
        print(f"  [LOG] Transaction failed for amount: {amount}")
        raise  # Re-raises the SAME exception


try:
    process_transaction(100)
    process_transaction(-50)
except ValueError as e:
    print(f"  Caught re-raised error: {e}")

# --- Example 6.4: Raise from (chaining exceptions) ---
print("\n--- Example 6.4: Exception chaining with 'from' ---")


def load_config(filepath):
    """Load config, wrapping low-level errors in high-level ones."""
    try:
        with open(filepath, 'r') as f:
            return f.read()
    except FileNotFoundError as original:
        raise RuntimeError(
            f"Configuration missing: {filepath}"
        ) from original


try:
    config = load_config("/nonexistent/config.ini")
except RuntimeError as e:
    print(f"  RuntimeError: {e}")
    print(f"  Caused by: {e.__cause__}")

print()


# =============================================================================
# SECTION 7: CUSTOM EXCEPTIONS
# =============================================================================
print("=" * 70)
print("SECTION 7: CUSTOM EXCEPTIONS")
print("=" * 70)

# Custom exceptions let you create domain-specific error types.
# Think of it like a hospital having specific codes for different
# conditions instead of just saying "patient is sick."
#
# Exception hierarchy:
#   BaseException
#     +-- SystemExit
#     +-- KeyboardInterrupt
#     +-- Exception            <-- ALL your custom exceptions go here
#           +-- ValueError
#           +-- TypeError
#           +-- RuntimeError
#           +-- YourCustomError  <-- inherit from Exception (or a subclass)

# --- Example 7.1: Simple custom exception ---
print("\n--- Example 7.1: Simple custom exception ---")


class InsufficientFundsError(Exception):
    """Raised when a bank account has insufficient funds."""
    pass


class InvalidAmountError(Exception):
    """Raised when a transaction amount is invalid."""
    pass


class BankAccount:
    """A simple bank account with custom exceptions."""

    def __init__(self, owner, balance=0):
        self.owner = owner
        self.balance = balance

    def deposit(self, amount):
        if amount <= 0:
            raise InvalidAmountError(
                f"Deposit amount must be positive, got {amount}"
            )
        self.balance += amount
        print(f"  {self.owner}: Deposited ${amount:.2f}. "
              f"Balance: ${self.balance:.2f}")

    def withdraw(self, amount):
        if amount <= 0:
            raise InvalidAmountError(
                f"Withdrawal amount must be positive, got {amount}"
            )
        if amount > self.balance:
            raise InsufficientFundsError(
                f"Cannot withdraw ${amount:.2f}. "
                f"Balance: ${self.balance:.2f}. "
                f"Shortage: ${amount - self.balance:.2f}"
            )
        self.balance -= amount
        print(f"  {self.owner}: Withdrew ${amount:.2f}. "
              f"Balance: ${self.balance:.2f}")


account = BankAccount("Alice", 100)
transactions = [
    ("deposit", 50),
    ("withdraw", 30),
    ("withdraw", 200),    # Too much!
    ("deposit", -10),     # Negative!
]

for action, amount in transactions:
    try:
        if action == "deposit":
            account.deposit(amount)
        else:
            account.withdraw(amount)
    except InsufficientFundsError as e:
        print(f"  INSUFFICIENT FUNDS: {e}")
    except InvalidAmountError as e:
        print(f"  INVALID AMOUNT: {e}")

# --- Example 7.2: Custom exception with extra attributes ---
print("\n--- Example 7.2: Exception with extra data ---")


class InvalidAgeError(Exception):
    """Raised when an age value is invalid."""

    def __init__(self, age, message=None):
        self.age = age
        self.message = message or f"Invalid age: {age}"
        super().__init__(self.message)


class ValidationError(Exception):
    """Raised when input validation fails."""

    def __init__(self, field, value, reason):
        self.field = field
        self.value = value
        self.reason = reason
        message = f"Validation failed for '{field}': {reason} (got {value!r})"
        super().__init__(message)


def register_user(name, age, email):
    """Register a user with full validation."""
    if not name or not isinstance(name, str):
        raise ValidationError("name", name, "must be a non-empty string")
    if not isinstance(age, int) or age < 0 or age > 150:
        raise InvalidAgeError(age)
    if not isinstance(email, str) or "@" not in email:
        raise ValidationError("email", email, "must contain @")

    print(f"  Registered: {name}, age {age}, {email}")


test_users = [
    ("Alice", 25, "alice@example.com"),
    ("", 25, "bob@example.com"),
    ("Charlie", -5, "charlie@example.com"),
    ("Diana", 30, "diana-at-example"),
]

for name, age, email in test_users:
    try:
        register_user(name, age, email)
    except InvalidAgeError as e:
        print(f"  AGE ERROR: {e} (attempted age: {e.age})")
    except ValidationError as e:
        print(f"  VALIDATION ERROR: {e}")
        print(f"    Field: {e.field}, Value: {e.value!r}")

# --- Example 7.3: Exception hierarchy for a domain ---
print("\n--- Example 7.3: Exception hierarchy ---")


class GameError(Exception):
    """Base exception for all game errors."""
    pass


class PlayerError(GameError):
    """Errors related to player actions."""
    pass


class InventoryFullError(PlayerError):
    """Raised when player's inventory is full."""
    pass


class NotEnoughHealthError(PlayerError):
    """Raised when player doesn't have enough health."""
    pass


class WorldError(GameError):
    """Errors related to the game world."""
    pass


class InvalidLocationError(WorldError):
    """Raised when accessing an invalid location."""
    pass


# Now you can catch errors at different levels of specificity:

errors_to_test = [
    InventoryFullError("Inventory is full (50/50 items)"),
    NotEnoughHealthError("Need 20 HP, have 5 HP"),
    InvalidLocationError("Location (-1, 500) is out of bounds"),
]

for error in errors_to_test:
    try:
        raise error
    except PlayerError as e:
        print(f"  Player issue: {type(e).__name__}: {e}")
    except WorldError as e:
        print(f"  World issue: {type(e).__name__}: {e}")
    except GameError as e:
        print(f"  Game issue: {type(e).__name__}: {e}")

print()


# =============================================================================
# SECTION 8: BEST PRACTICES
# =============================================================================
print("=" * 70)
print("SECTION 8: BEST PRACTICES")
print("=" * 70)

# --- 8.1: EAFP vs LBYL ---
print("\n--- 8.1: EAFP vs LBYL ---")

# LBYL = "Look Before You Leap"
#   Check if something is safe BEFORE doing it.
#   Like checking if the pool has water before diving in.
#
# EAFP = "Easier to Ask Forgiveness than Permission"
#   Just try it and handle the error if it happens.
#   Like diving in and climbing out if it's empty.
#
# Python PREFERS EAFP! It's more Pythonic and often faster.

sample_dict = {"name": "Alice", "age": 25}

# LBYL style (checking first):
print("  LBYL style:")
if "name" in sample_dict:
    print(f"    Name: {sample_dict['name']}")
if "phone" in sample_dict:
    print(f"    Phone: {sample_dict['phone']}")
else:
    print("    Phone: not available")

# EAFP style (try first, handle error):
print("  EAFP style (Pythonic):")
try:
    print(f"    Name: {sample_dict['name']}")
except KeyError:
    print("    Name: not available")

try:
    print(f"    Phone: {sample_dict['phone']}")
except KeyError:
    print("    Phone: not available")

# Even better — use dict.get() for this specific case:
print("  Best for dicts: .get() method:")
print(f"    Name: {sample_dict.get('name', 'not available')}")
print(f"    Phone: {sample_dict.get('phone', 'not available')}")

# --- 8.2: Keep try blocks SMALL ---
print("\n--- 8.2: Keep try blocks small ---")

print("""
  BAD:
    try:
        data = read_file(path)      # Could raise FileNotFoundError
        parsed = parse_data(data)    # Could raise ValueError
        result = calculate(parsed)   # Could raise ZeroDivisionError
        save_result(result)          # Could raise PermissionError
    except Exception:
        print("Something went wrong")  # WHICH thing? No idea!

  GOOD:
    try:
        data = read_file(path)
    except FileNotFoundError:
        print("File not found")
        return

    try:
        parsed = parse_data(data)
    except ValueError as e:
        print(f"Invalid data: {e}")
        return

    # ... each risky operation has its own handler
""")

# --- 8.3: Don't silence errors ---
print("--- 8.3: Don't silence errors ---")

print("""
  TERRIBLE (silent failure — bugs become invisible):
    try:
        important_operation()
    except Exception:
        pass  # Swallowing errors is a debugging nightmare!

  BAD (slightly better, but still hides the problem):
    try:
        important_operation()
    except Exception:
        print("Error occurred")  # What error? Where? Why?

  GOOD (log the full error):
    try:
        important_operation()
    except Exception as e:
        logger.error(f"Operation failed: {e}", exc_info=True)
        raise  # Or handle appropriately
""")

# --- 8.4: Don't use exceptions for flow control ---
print("--- 8.4: Don't use exceptions for flow control ---")

# BAD: Using StopIteration to end a loop (reinventing the wheel)
print("  BAD: Using exceptions as loop control:")
items = [1, 2, 3]
index = 0
count = 0
try:
    while True:
        _ = items[index]
        count += 1
        index += 1
except IndexError:
    pass
print(f"    Counted {count} items (works but is ugly!)")

# GOOD: Use a for loop
print("  GOOD: Using a for loop:")
count = sum(1 for _ in items)
print(f"    Counted {count} items (clean and Pythonic)")

# --- 8.5: Use specific exception types ---
print("\n--- 8.5: Specificity hierarchy ---")
print("""
  Most specific (BEST):
    except FileNotFoundError:

  Somewhat specific:
    except OSError:

  Very broad (use sparingly):
    except Exception:

  NEVER use:
    except:              # Catches KeyboardInterrupt!
    except BaseException: # Same problem
""")

# --- 8.6: Practical — robust input function ---
print("--- 8.6: Robust number parsing ---")


def parse_positive_integer(text):
    """
    Parse a string as a positive integer with clear error messages.
    Demonstrates multiple layers of validation.
    """
    # Type check
    if not isinstance(text, str):
        raise TypeError(
            f"Expected string input, got {type(text).__name__}"
        )

    # Empty check
    stripped = text.strip()
    if not stripped:
        raise ValueError("Input is empty")

    # Numeric check
    try:
        value = int(stripped)
    except ValueError:
        raise ValueError(
            f"Cannot convert '{stripped}' to an integer"
        )

    # Range check
    if value <= 0:
        raise ValueError(
            f"Expected positive number, got {value}"
        )

    return value


test_inputs = ["42", "  7  ", "-3", "abc", "", "0", None]
for inp in test_inputs:
    try:
        result = parse_positive_integer(inp)
        print(f"  '{inp}' -> {result}")
    except (TypeError, ValueError) as e:
        print(f"  {inp!r} -> Error: {e}")

print()


# =============================================================================
# SECTION 9: CONTEXT MANAGERS AND EXCEPTION SAFETY
# =============================================================================
print("=" * 70)
print("SECTION 9: CONTEXT MANAGERS AND EXCEPTION SAFETY")
print("=" * 70)

# The 'with' statement is closely tied to exception handling.
# It guarantees cleanup even if an exception occurs.
#
# Think of 'with' like a responsible friend:
#   "Don't worry about locking up when you leave.
#    I'll make sure everything is cleaned up, even if
#    you leave in a hurry."

# --- Example 9.1: How 'with' relates to try/finally ---
print("\n--- Example 9.1: 'with' is like try/finally ---")

# These two are equivalent:

# Manual way:
print("  Manual (try/finally):")
import tempfile as _tf  # noqa: E402
_tmp = _tf.NamedTemporaryFile(mode='w', suffix='.txt', delete=False)
_tmp_path = _tmp.name
_tmp.close()

f = open(_tmp_path, 'w')
try:
    f.write("Hello!\n")
    print("    Wrote to file")
finally:
    f.close()
    print("    File closed (finally block)")

# Context manager way:
print("  Context manager (with):")
with open(_tmp_path, 'w') as f:
    f.write("Hello!\n")
    print("    Wrote to file")
print("    File closed automatically")
os.unlink(_tmp_path)

# --- Example 9.2: contextlib.suppress ---
print("\n--- Example 9.2: contextlib.suppress ---")

# Sometimes you want to silently ignore a specific exception.
# contextlib.suppress is cleaner than try/except/pass.

# Instead of:
try:
    os.remove("/nonexistent_file_12345.txt")
except FileNotFoundError:
    pass  # File doesn't exist, that's fine

# Use this:
with contextlib.suppress(FileNotFoundError):
    os.remove("/nonexistent_file_12345.txt")
    # If FileNotFoundError occurs, it's silently suppressed

print("  Suppressed FileNotFoundError for nonexistent file")

# More examples of suppress:
with contextlib.suppress(ValueError):
    num = int("not a number")  # ValueError silently suppressed
print("  Suppressed ValueError for 'not a number'")

# You can suppress multiple exception types:
with contextlib.suppress(KeyError, IndexError):
    data = {}
    value = data["missing_key"]
print("  Suppressed KeyError for missing dict key")

# WARNING: Only use suppress when you TRULY don't care about the error.
# Don't use it to hide bugs!

# --- Example 9.3: Building your own context manager ---
print("\n--- Example 9.3: Custom context manager ---")


class Timer:
    """A context manager that times code execution."""

    def __init__(self, label=""):
        self.label = label
        self.start = None
        self.end = None

    def __enter__(self):
        import time
        self.start = time.time()
        print(f"  [{self.label}] Timer started")
        return self

    def __exit__(self, exc_type, exc_val, exc_tb):
        import time
        self.end = time.time()
        elapsed = self.end - self.start
        if exc_type is not None:
            print(f"  [{self.label}] Exception occurred: {exc_val}")
        print(f"  [{self.label}] Elapsed: {elapsed:.4f} seconds")
        return False  # Don't suppress exceptions


# Normal usage
with Timer("sum test"):
    total = sum(range(1_000_000))
    print(f"  Sum: {total}")

# Usage with an exception
print()
try:
    with Timer("error test"):
        result = 1 / 0
except ZeroDivisionError:
    print("  Caught the ZeroDivisionError after timer cleanup")

# --- Example 9.4: contextlib for simple context managers ---
print("\n--- Example 9.4: @contextmanager decorator ---")

from contextlib import contextmanager  # noqa: E402


@contextmanager
def temporary_value(dictionary, key, temp_value):
    """
    Temporarily set a value in a dictionary, then restore the original.
    Like borrowing something and putting it back when you're done.
    """
    original = dictionary.get(key, None)
    had_key = key in dictionary
    dictionary[key] = temp_value
    print(f"  Set '{key}' to {temp_value!r}")
    try:
        yield dictionary
    finally:
        if had_key:
            dictionary[key] = original
            print(f"  Restored '{key}' to {original!r}")
        else:
            del dictionary[key]
            print(f"  Removed temporary key '{key}'")


config = {"debug": False, "version": "1.0"}
print(f"  Before: {config}")

with temporary_value(config, "debug", True) as cfg:
    print(f"  During: {cfg}")

print(f"  After:  {config}")

print()


# =============================================================================
# EXERCISES
# =============================================================================
print("=" * 70)
print("EXERCISES")
print("=" * 70)

print("""
EXERCISE 1: Safe Calculator
    Write a function safe_calculate(expression_str) that takes a string
    like "10 + 5" or "20 / 0" and returns the result. Handle:
    - ZeroDivisionError (division by zero)
    - ValueError (invalid numbers like "abc + 5")
    - Invalid operator (anything other than +, -, *, /)

    Example:
        safe_calculate("10 + 5")   -> 15.0
        safe_calculate("20 / 0")   -> "Error: division by zero"
        safe_calculate("abc + 5")  -> "Error: invalid number"

EXERCISE 2: Retry Decorator
    Write a function retry(func, max_attempts=3) that calls a function
    and retries it up to max_attempts times if it raises an exception.
    Print each attempt. If all attempts fail, raise the last exception.

    Example:
        import random
        def flaky():
            if random.random() < 0.7:
                raise ConnectionError("Server busy")
            return "Success!"
        result = retry(flaky, max_attempts=5)

EXERCISE 3: Validated Student Record
    Create a Student class that validates all inputs:
    - name: must be a non-empty string (raise ValueError if not)
    - age: must be int between 5 and 100 (raise InvalidAgeError)
    - grade: must be float between 0 and 100 (raise ValueError)
    Create 5 student objects with a mix of valid/invalid data and
    handle all exceptions.

EXERCISE 4: Nested Exception Handler
    Write a function process_nested_data(data, path) that accesses
    nested dictionaries/lists using a path like "users.0.address.city".
    Handle KeyError, IndexError, and TypeError at each step, providing
    a helpful message about WHERE in the path the error occurred.

    Example:
        data = {"users": [{"name": "Alice", "address": {"city": "NY"}}]}
        process_nested_data(data, "users.0.address.city")  -> "NY"
        process_nested_data(data, "users.5.name")  -> "IndexError at 'users.5'"

EXERCISE 5: Exception Logger
    Write a decorator called @log_exceptions that:
    1. Catches any exception raised by the decorated function
    2. Prints the exception type, message, and function name
    3. Re-raises the exception

    Example:
        @log_exceptions
        def divide(a, b):
            return a / b

        divide(10, 0)
        # Prints: "[ERROR] ZeroDivisionError in divide(): division by zero"
        # Then re-raises the ZeroDivisionError
""")


# =============================================================================
# SUMMARY
# =============================================================================
print("=" * 70)
print("SUMMARY")
print("=" * 70)
print()
print("Lesson 16 complete! You now know how to:")
print("  - Understand what exceptions are and read tracebacks")
print("  - Use try/except to catch specific exceptions")
print("  - Use else (success path) and finally (guaranteed cleanup)")
print("  - Raise exceptions for input validation")
print("  - Create custom exception classes for your domain")
print("  - Follow best practices (EAFP, small try blocks, no silencing)")
print("  - Use context managers for exception-safe resource management")
print()
print("Remember: Exception handling is your program's safety net.")
print("A program that crashes is WORSE than one that handles errors")
print("gracefully, even if the error handling isn't perfect.")

# Clean up the sys import side effect check
_ = sys.version  # Just to ensure sys was used
