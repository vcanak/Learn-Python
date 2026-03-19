"""
=============================================================
  TOPIC 6 — MAGIC (DUNDER) METHODS
=============================================================
Magic methods (also called "dunder" methods -- double underscore)
let you define how your objects interact with Python's built-in
operations: print, +, len, [], in, for, ==, <, with, etc.

REAL-WORLD ANALOGY:
  Imagine your class is a new employee.  Magic methods are like
  teaching that employee how to respond to standard requests:
  - "Introduce yourself" -> __str__
  - "Show your ID"       -> __repr__
  - "How big are you?"   -> __len__
  - "Can I find X in you?" -> __contains__
  Without these, Python doesn't know how to handle your object
  in common situations.

They are the mechanism behind polymorphism and operator overloading.

Common categories:
  1. Object creation & representation
  2. Comparison
  3. Arithmetic
  4. Container / sequence protocol
  5. Context managers (with statement)
  6. Callable objects
  7. Hashing
"""

from functools import total_ordering
import time


# =============================================================
# 1 - Object Creation & Representation
# =============================================================
# __init__  -> constructor (initialise the object)
# __str__   -> human-readable string, called by print() and str()
# __repr__  -> unambiguous string, called by repr() and in the console
# __del__   -> destructor, called when the object is garbage-collected
#
# KEY DIFFERENCE between __str__ and __repr__:
#   __str__  is for HUMANS: "Widget: $9.99"
#   __repr__ is for DEVELOPERS: "Product('Widget', 9.99)"
#   A good __repr__ could recreate the object if you pasted it.

class Product:
    def __init__(self, name, price):
        self.name = name
        self.price = price
        print(f"  [__init__] {name} created")

    def __str__(self):
        """Called by print() and str().  Human-friendly."""
        return f"{self.name}: ${self.price:.2f}"

    def __repr__(self):
        """Called by repr(), in the console, and inside lists."""
        return f"Product('{self.name}', {self.price})"

    def __del__(self):
        """Called when the object is deleted / garbage collected.
        Rarely used in practice -- mainly for resource cleanup.
        """
        print(f"  [__del__] {self.name} destroyed")


p = Product("Widget", 9.99)
print(p)           # Widget: $9.99       <- __str__
print(repr(p))     # Product('Widget', 9.99)  <- __repr__
print(f"In f-string: {p}")  # uses __str__
print([p])         # [Product('Widget', 9.99)]  <- __repr__ in lists
del p              # [__del__] Widget destroyed
print()


# =============================================================
# 2 - Comparison Methods
# =============================================================
# __eq__  ->  ==        __ne__  ->  !=
# __lt__  ->  <         __gt__  ->  >
# __le__  ->  <=        __ge__  ->  >=
#
# TIP: Use @total_ordering from functools.  You only need to
# define __eq__ and ONE of __lt__/__gt__/__le__/__ge__, and
# Python auto-generates the rest!
#
# WHY return NotImplemented?
#   If you compare Temperature with a non-Temperature object,
#   returning NotImplemented tells Python: "I don't know how to
#   handle this."  Python then tries the OTHER object's comparison.

@total_ordering
class Temperature:
    def __init__(self, celsius):
        self.celsius = celsius

    def __eq__(self, other):
        if not isinstance(other, Temperature):
            return NotImplemented
        return self.celsius == other.celsius

    def __lt__(self, other):
        if not isinstance(other, Temperature):
            return NotImplemented
        return self.celsius < other.celsius

    def __str__(self):
        return f"{self.celsius} C"


temps = [
    Temperature(100), Temperature(0),
    Temperature(37), Temperature(-40),
]
temps.sort()   # uses __lt__ to determine order
print("Sorted temperatures:", [str(t) for t in temps])
# [-40 C, 0 C, 37 C, 100 C]

print(f"0 C == 0 C: {Temperature(0) == Temperature(0)}")    # True
print(f"0 C >= 37 C: {Temperature(0) >= Temperature(37)}")  # False
print()


# =============================================================
# 3 - Arithmetic Methods
# =============================================================
# __add__  -> +     __radd__  -> reflected +  (other + self)
# __sub__  -> -     __mul__   -> *
# __truediv__ -> /  __floordiv__ -> //
# __mod__  -> %     __pow__   -> **
# __neg__  -> -self (unary minus)
#
# WHAT IS __radd__?
#   When you write:  5 + z1
#   Python first tries:  (5).__add__(z1)  -- int doesn't know ComplexNum
#   That fails, so Python tries:  z1.__radd__(5)
#   __radd__ handles the "reflected" case where our object is on the RIGHT.

class ComplexNum:
    """Custom complex number to demonstrate arithmetic dunders.

    A complex number has a real part and an imaginary part.
    Example: 3 + 4i  (real=3, imag=4)
    """

    def __init__(self, real, imag=0):
        self.real = real
        self.imag = imag

    def __add__(self, other):
        """self + other: adds real parts and imaginary parts."""
        if isinstance(other, (int, float)):
            return ComplexNum(self.real + other, self.imag)
        return ComplexNum(
            self.real + other.real,
            self.imag + other.imag,
        )

    def __radd__(self, other):
        """other + self: called when the LEFT operand doesn't
        know how to add (e.g., 5 + ComplexNum).
        """
        return self.__add__(other)

    def __sub__(self, other):
        if isinstance(other, (int, float)):
            return ComplexNum(self.real - other, self.imag)
        return ComplexNum(
            self.real - other.real,
            self.imag - other.imag,
        )

    def __mul__(self, other):
        if isinstance(other, (int, float)):
            return ComplexNum(self.real * other, self.imag * other)
        # (a+bi)(c+di) = (ac-bd) + (ad+bc)i
        return ComplexNum(
            self.real * other.real - self.imag * other.imag,
            self.real * other.imag + self.imag * other.real,
        )

    def __neg__(self):
        """Unary minus: -z  negates both parts."""
        return ComplexNum(-self.real, -self.imag)

    def __abs__(self):
        """abs(z): returns the magnitude (distance from origin)."""
        return (self.real ** 2 + self.imag ** 2) ** 0.5

    def __eq__(self, other):
        if isinstance(other, (int, float)):
            return self.real == other and self.imag == 0
        return self.real == other.real and self.imag == other.imag

    def __str__(self):
        if self.imag >= 0:
            return f"{self.real} + {self.imag}i"
        return f"{self.real} - {abs(self.imag)}i"

    def __repr__(self):
        return f"ComplexNum({self.real}, {self.imag})"


z1 = ComplexNum(3, 4)
z2 = ComplexNum(1, -2)

print(f"z1 = {z1}")             # 3 + 4i
print(f"z2 = {z2}")             # 1 - 2i
print(f"z1 + z2 = {z1 + z2}")   # 4 + 2i
print(f"z1 - z2 = {z1 - z2}")   # 2 + 6i
print(f"z1 * z2 = {z1 * z2}")   # 11 - 2i
print(f"-z1 = {-z1}")           # -3 - 4i
print(f"|z1| = {abs(z1)}")      # 5.0
print(f"5 + z1 = {5 + z1}")     # 8 + 4i  (uses __radd__)
print()


# =============================================================
# 4 - Container / Sequence Protocol
# =============================================================
# These methods let your object behave like a list or dict:
#
# __len__       -> len(obj)             "how many items?"
# __getitem__   -> obj[key]             "give me item at key"
# __setitem__   -> obj[key] = val       "set item at key"
# __delitem__   -> del obj[key]         "delete item at key"
# __contains__  -> 'x' in obj           "is x inside?"
# __iter__      -> for x in obj         "iterate over items"
#
# BONUS: if you implement __getitem__, Python automatically
# gives you basic iteration (for loops) for free!

class TodoList:
    """A todo list that behaves like a Python container.

    You can use len(), [], 'in', 'for', and 'del' on it
    because we implement the corresponding dunder methods.
    """

    def __init__(self, name):
        self.name = name
        self._items = []

    def add(self, task):
        """Add a task to the list."""
        self._items.append({"task": task, "done": False})

    def complete(self, index):
        """Mark a task as done by its index."""
        self._items[index]["done"] = True

    def __len__(self):
        """len(todo) -> total number of tasks."""
        return len(self._items)

    def __getitem__(self, index):
        """todo[0] -> access a task by index."""
        return self._items[index]

    def __delitem__(self, index):
        """del todo[0] -> remove a task by index."""
        del self._items[index]

    def __contains__(self, task_name):
        """'Write tests' in todo -> check if a task name exists."""
        return any(item["task"] == task_name for item in self._items)

    def __iter__(self):
        """for task in todo -> yields only INCOMPLETE tasks.

        The 'yield' keyword makes this a generator -- it produces
        values one at a time as the for-loop asks for them.
        """
        for item in self._items:
            if not item["done"]:
                yield item["task"]

    def __str__(self):
        lines = [f"Todo: {self.name} ({len(self)} tasks):"]
        for i, item in enumerate(self._items):
            status = "[x]" if item["done"] else "[ ]"
            lines.append(f"  {status} {i}. {item['task']}")
        return "\n".join(lines)


todo = TodoList("Sprint 5")
todo.add("Fix login bug")
todo.add("Write tests")
todo.add("Update docs")
todo.add("Code review")

todo.complete(0)
todo.complete(2)

print(todo)
print(f"\nTotal items: {len(todo)}")
print(f"'Write tests' in list: {'Write tests' in todo}")
print(f"Item at [1]: {todo[1]}")

print("\nIncomplete tasks:")
for task in todo:   # uses __iter__ -- only incomplete
    print(f"  -> {task}")

del todo[3]
print(f"\nAfter deleting index 3: {len(todo)} items")
print()


# =============================================================
# 5 - Context Manager Protocol (__enter__ / __exit__)
# =============================================================
# Context managers are used with the 'with' statement.
# They guarantee cleanup code runs, even if an error occurs.
#
# COMMON USE CASES: file handling, database connections, timers,
# locks (thread safety), temporary state changes.
#
# __enter__ runs at the START of the 'with' block.
#   Returns the object that gets bound by 'as'.
# __exit__ runs at the END of the 'with' block (always!).
#   Even if an exception occurred inside the block.

class Timer:
    """Measures how long a block of code takes.

    Usage:
        with Timer() as t:
            # code to measure
        print(t.elapsed)
    """

    def __enter__(self):
        """Called when entering the 'with' block."""
        self.start = time.time()
        print("  Timer started")
        return self   # this becomes 't' in 'with Timer() as t'

    def __exit__(self, exc_type, exc_val, exc_tb):
        """Called when leaving the 'with' block.

        The three parameters contain exception info (if any).
        Returning False means: don't suppress exceptions.
        """
        self.elapsed = time.time() - self.start
        print(f"  Timer stopped: {self.elapsed:.4f} seconds")
        return False  # don't suppress exceptions


print("Context manager example:")
with Timer() as t:
    total = sum(range(1_000_000))

print(f"  Result: {total}, Time: {t.elapsed:.4f}s")
print()


class FileManager:
    """A custom file handler demonstrating __enter__/__exit__.

    This shows the PATTERN that Python's built-in open() uses
    when you write: with open('file.txt') as f:
    """

    def __init__(self, filename, mode):
        self.filename = filename
        self.mode = mode
        self.file = None

    def __enter__(self):
        self.file = open(self.filename, self.mode)
        print(f"  Opened '{self.filename}' in '{self.mode}' mode")
        return self.file

    def __exit__(self, exc_type, exc_val, exc_tb):
        if self.file:
            self.file.close()
            print(f"  Closed '{self.filename}'")
        if exc_type:
            print(f"  Exception caught: {exc_val}")
        return False


# (Skipping actual file operations to keep output clean)


# =============================================================
# 6 - Callable Objects (__call__)
# =============================================================
# __call__ lets you use an object AS IF it were a function.
# When you write  double(5), Python calls double.__call__(5).
#
# WHY IS THIS USEFUL?
#   - Objects can store STATE between calls (unlike regular functions).
#   - You can create configurable "function-like" objects.
#   - Great for callbacks, decorators, and stateful computations.

class Multiplier:
    """A callable object that multiplies by a fixed factor.

    We create the object once with a factor, then CALL it
    like a function on different values:
        double = Multiplier(2)
        double(5)   -> 10
        double(100) -> 200
    """

    def __init__(self, factor):
        self.factor = factor

    def __call__(self, value):
        """This is what runs when you write: multiplier(value)"""
        return value * self.factor


double = Multiplier(2)
triple = Multiplier(3)

print(f"double(5) = {double(5)}")    # 10  -- object called like a function!
print(f"triple(5) = {triple(5)}")    # 15
print(f"callable(double): {callable(double)}")  # True
print()


class RunningAverage:
    """A callable that maintains a running average.

    Each time you call it with a new value, it adds the value
    to its internal list and returns the updated average.
    This is only possible because objects can store state!
    """

    def __init__(self):
        self._values = []

    def __call__(self, value):
        self._values.append(value)
        return sum(self._values) / len(self._values)


avg = RunningAverage()
print(f"Add 10: avg = {avg(10):.2f}")   # 10.00
print(f"Add 20: avg = {avg(20):.2f}")   # 15.00
print(f"Add 30: avg = {avg(30):.2f}")   # 20.00
print()


# =============================================================
# 7 - __hash__ and Using Objects in Sets/Dicts
# =============================================================
# To put objects in a set or use them as dict keys, Python needs
# to know two things:
#   1. Are two objects EQUAL?       -> __eq__
#   2. What is the object's HASH?   -> __hash__
#
# RULE: if two objects are equal (__eq__ returns True),
# they MUST have the same hash.  Python uses the hash to
# quickly find objects in sets and dicts.

class Color:
    def __init__(self, r, g, b):
        self.r = r
        self.g = g
        self.b = b

    def __eq__(self, other):
        return (self.r, self.g, self.b) == (other.r, other.g, other.b)

    def __hash__(self):
        """Hash based on the same data used in __eq__."""
        return hash((self.r, self.g, self.b))

    def __str__(self):
        return f"Color({self.r}, {self.g}, {self.b})"


# Sets use __hash__ and __eq__ to detect duplicates:
colors = {Color(255, 0, 0), Color(0, 255, 0), Color(255, 0, 0)}
print(f"Unique colors: {len(colors)}")   # 2 (duplicate removed)

# Dicts use __hash__ and __eq__ for key lookup:
color_names = {Color(255, 0, 0): "Red", Color(0, 255, 0): "Green"}
print(f"Color name: {color_names[Color(255, 0, 0)]}")  # Red
print()


# =============================================================
# 8 - Summary: Common Magic Methods Reference
# =============================================================
# +------------------+--------------------+------------------------+
# | Category         | Method             | Triggered by           |
# +------------------+--------------------+------------------------+
# | Creation         | __init__           | MyClass()              |
# |                  | __new__            | (before __init__)      |
# |                  | __del__            | del obj / GC           |
# +------------------+--------------------+------------------------+
# | Representation   | __str__            | print(), str()         |
# |                  | __repr__           | repr(), console        |
# |                  | __format__         | format(), f-strings    |
# +------------------+--------------------+------------------------+
# | Comparison       | __eq__, __ne__     | ==, !=                 |
# |                  | __lt__, __gt__     | <, >                   |
# |                  | __le__, __ge__     | <=, >=                 |
# +------------------+--------------------+------------------------+
# | Arithmetic       | __add__, __sub__   | +, -                   |
# |                  | __mul__,__truediv__| *, /                   |
# |                  | __mod__, __pow__   | %, **                  |
# |                  | __neg__, __abs__   | -obj, abs(obj)         |
# +------------------+--------------------+------------------------+
# | Container        | __len__            | len()                  |
# |                  | __getitem__        | obj[key]               |
# |                  | __setitem__        | obj[key] = val         |
# |                  | __delitem__        | del obj[key]           |
# |                  | __contains__       | x in obj               |
# |                  | __iter__           | for x in obj           |
# +------------------+--------------------+------------------------+
# | Context          | __enter__          | with obj as x:         |
# |                  | __exit__           | (end of with block)    |
# +------------------+--------------------+------------------------+
# | Callable         | __call__           | obj()                  |
# +------------------+--------------------+------------------------+
# | Hashing          | __hash__           | hash(), set(), dict    |
# +------------------+--------------------+------------------------+


# =============================================================
#  EXERCISES
# =============================================================
"""
EXERCISE 1 - RichString
-------------------------
Create a class `RichString` that wraps a string and adds:
  - __add__ -> concatenation
  - __mul__ -> repetition
  - __len__ -> length
  - __getitem__ -> indexing and slicing
  - __contains__ -> 'x' in rs
  - __eq__ -> comparison (case-insensitive)
  - __str__ / __repr__


EXERCISE 2 - Matrix Class with Dunders
----------------------------------------
Create a `Matrix` class for 2x2 matrices:
  - __add__ -> matrix addition
  - __mul__ -> matrix multiplication (2x2 x 2x2)
  - __eq__ -> element-wise equality
  - __str__ -> pretty print
  - __getitem__ -> m[row, col]
  - determinant() method -> ad - bc


EXERCISE 3 - Stack (Container Protocol)
-----------------------------------------
Create a `Stack` class with:
  - push(item), pop(), peek()
  - __len__ -> number of items
  - __contains__ -> check if item in stack
  - __iter__ -> iterate top to bottom
  - __bool__ -> True if non-empty
  - __str__ -> visual stack representation


EXERCISE 4 - DatabaseConnection (Context Manager)
---------------------------------------------------
Create a `DatabaseConnection` class that:
  - __enter__ prints "Connected to {db_name}"
  - __exit__ prints "Disconnected from {db_name}"
  - If an exception occurs in the with block, __exit__ logs it
  - Has execute(query) that just prints the query
  - Has a query_count attribute

  with DatabaseConnection("mydb") as db:
      db.execute("SELECT * FROM users")
      db.execute("INSERT INTO logs ...")
  # prints: Connected, 2 queries, Disconnected


EXERCISE 5 - Polynomial (__call__ + arithmetic)
-------------------------------------------------
Create a `Polynomial` class:
  - Initialized with coefficients: Polynomial(1, -3, 2) -> x^2 - 3x + 2
  - __call__(x) evaluates the polynomial at x
  - __add__ adds two polynomials
  - __str__ -> "x^2 - 3x + 2"
  - degree property -> highest power

  p = Polynomial(1, -3, 2)
  print(p(5))    # 12  (25 - 15 + 2)
  print(p)       # x^2 - 3x + 2
"""
