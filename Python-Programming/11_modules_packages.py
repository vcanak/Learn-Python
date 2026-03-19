"""
==============================================================================
                  PYTHON MODULES & PACKAGES - COMPLETE GUIDE
==============================================================================

Modules and packages are how Python organizes code into reusable, manageable
pieces. Understanding them is essential for writing clean, professional code
and leveraging the massive ecosystem of Python libraries.

Topics Covered:
    1. What are Modules?
    2. Importing Modules (All the Ways)
    3. The Standard Library (Detailed Exploration)
    4. Creating Your Own Modules
    5. Packages
    6. Installing Third-Party Packages
    7. Exercises

==============================================================================
"""

# Standard library imports (used throughout this file)
import math
import random
import datetime
import os
import sys
import json
import string
import collections
import itertools
import functools
import statistics
import time

# ============================================================================
# SECTION 1: WHAT ARE MODULES?
# ============================================================================

# A module is simply a .py file containing Python code.
# That's it! Any .py file you create is already a module.

# Real-world analogy #1: A TOOLBOX.
# Imagine a big toolbox with many compartments. Each compartment (module)
# has specific tools: one for math (calculators, protractors), one for
# strings (scissors, tape), one for files (folders, labels).
# You open only the compartments you need for your current project.

# Real-world analogy #2: A KITCHEN.
# Your kitchen has drawers and cabinets. The "silverware drawer" is one
# module (forks, knives, spoons). The "spice cabinet" is another module.
# You don't dump everything on the counter -- you grab what you need.

# Real-world analogy #3: A LIBRARY.
# Each book (module) covers a specific topic. You don't read the entire
# library -- you check out the books relevant to your project.

# WHY modules matter:
# 1. CODE REUSE: Write once, use everywhere.
#    Instead of copying math functions into every file, import math.
#
# 2. ORGANIZATION: Break large programs into manageable pieces.
#    A 10,000-line file is a nightmare. Ten 1,000-line files are manageable.
#
# 3. NAMESPACE SEPARATION: Avoid name collisions.
#    Two modules can both have a function called "process()" without conflict.
#    You call them as module1.process() and module2.process().

print("=" * 60)
print("SECTION 1: What Are Modules?")
print("=" * 60)
print()

# Every .py file you've been writing IS a module.
# This very file (12_modules_packages.py) is a module!
print("This file's name as a module:", __name__)
# When run directly: __name__ == "__main__"
# When imported: __name__ == "12_modules_packages"

# Python comes with HUNDREDS of built-in modules called the "Standard Library"
# You've probably already used some: math, random, os, sys, json, etc.

print()


# ============================================================================
# SECTION 2: IMPORTING MODULES (ALL THE WAYS)
# ============================================================================

print("=" * 60)
print("SECTION 2: Importing Modules")
print("=" * 60)
print()

# There are several ways to import modules. Each has its pros and cons.

# -------------------------------------------------------
# Method 1: import module_name
# -------------------------------------------------------
# Imports the entire module. Access everything via module_name.item

# import math  (already imported at top of file)

print("--- Method 1: import math ---")
print("math.sqrt(16):", math.sqrt(16))          # 4.0
print("math.pi:", math.pi)                       # 3.14159...
print("math.ceil(4.2):", math.ceil(4.2))         # 5
print("math.floor(4.8):", math.floor(4.8))       # 4

# PROS: Clear where each function comes from (math.sqrt vs sqrt)
# CONS: More typing (math.sqrt instead of just sqrt)

print()

# -------------------------------------------------------
# Method 2: from module_name import specific_item
# -------------------------------------------------------
# Imports specific items directly into your namespace.

from math import sqrt, pi, ceil  # noqa: E402

print("--- Method 2: from math import sqrt, pi, ceil  # noqa: E402 ---")
print("sqrt(25):", sqrt(25))        # 5.0 (no need for math.sqrt)
print("pi:", pi)                     # 3.14159...
print("ceil(3.1):", ceil(3.1))       # 4

# PROS: Less typing, cleaner code
# CONS: Can cause name collisions if two modules have same-named items

print()

# -------------------------------------------------------
# Method 3: from module_name import *  (AVOID THIS!)
# -------------------------------------------------------
# Imports EVERYTHING from the module into your namespace.

# from math import *  # DON'T DO THIS in real code!

# WHY IT'S BAD:
# 1. You don't know what got imported
# 2. It can overwrite your existing variables silently!
#    Example: if you had a variable called "log", importing *
#    from math would overwrite it with math.log!
# 3. Makes code hard to debug -- where did this function come from?
# 4. PEP 8 (Python style guide) explicitly discourages it

# The ONLY acceptable use is in interactive Python shell for quick testing.

print("--- Method 3: from math import * (BAD PRACTICE!) ---")
print("This is shown for awareness. AVOID in real code!")

print()

# -------------------------------------------------------
# Method 4: import module_name as alias
# -------------------------------------------------------
# Import with a shorter name (alias).

# Common conventions in the Python world:
# import numpy as np
# import pandas as pd
# import matplotlib.pyplot as plt
# import tensorflow as tf

import math as m  # noqa: E402
import datetime as dt  # noqa: E402, F401 (demo only)
import collections as col  # noqa: E402, F401 (demo only)

print("--- Method 4: import math as m ---")
print("m.sqrt(49):", m.sqrt(49))
print("m.factorial(5):", m.factorial(5))

# PROS: Shorter names, especially for long module names
# CONS: Non-standard aliases can confuse readers

print()

# -------------------------------------------------------
# Method 5: from module import item as alias
# -------------------------------------------------------
# Rename specific imports.

from math import factorial as fact  # noqa: E402
from math import gcd as greatest_common_divisor  # noqa: E402

print("--- Method 5: from math import factorial as fact ---")
print("fact(6):", fact(6))                              # 720
print("greatest_common_divisor(12, 8):",
      greatest_common_divisor(12, 8))                   # 4

# Useful when:
# - Two modules have functions with the same name
# - The original name is confusing or too long

print()

# -------------------------------------------------------
# Import order convention (PEP 8)
# -------------------------------------------------------
# 1. Standard library imports (math, os, sys, json)
# 2. Related third-party imports (numpy, pandas, requests)
# 3. Local application/library imports (your own modules)
# Separate each group with a blank line.

print("--- Import Order Convention (PEP 8) ---")
print("1. Standard library (math, os, sys)")
print("2. Third-party (numpy, pandas, requests)")
print("3. Local (your own modules)")
print("Separate groups with a blank line.")

print()

# -------------------------------------------------------
# Checking what's inside a module
# -------------------------------------------------------
print("--- Checking module contents ---")
print("Everything in math module:")
math_items = [item for item in dir(math) if not item.startswith('_')]
print(math_items[:15], "... and more")
print(f"Total public items in math: {len(math_items)}")

# help() gives detailed documentation:
# help(math.sqrt)  # Uncomment to see full docs

print()


# ============================================================================
# SECTION 3: THE STANDARD LIBRARY (DETAILED EXPLORATION)
# ============================================================================

print("=" * 60)
print("SECTION 3: The Standard Library")
print("=" * 60)
print()

# Python's standard library is famously described as "batteries included."
# It provides modules for almost everything: math, files, networking,
# databases, testing, web, JSON, CSV, dates, regex, and much more.

# -------------------------------------------------------
# 3.1 math - Mathematical functions
# -------------------------------------------------------
# Analogy: A scientific calculator with all the buttons.

print("--- 3.1 math module ---")

# Basic operations
print("sqrt(144):", math.sqrt(144))               # 12.0
print("pow(2, 10):", math.pow(2, 10))              # 1024.0
print("factorial(7):", math.factorial(7))           # 5040
print("gcd(24, 36):", math.gcd(24, 36))            # 12

# Rounding
print("ceil(4.01):", math.ceil(4.01))              # 5
print("floor(4.99):", math.floor(4.99))            # 4

# Constants
print("pi:", math.pi)                              # 3.141592653589793
print("e:", math.e)                                # 2.718281828459045
print("tau (2*pi):", math.tau)                     # 6.283185307179586
print("inf:", math.inf)                            # inf

# Logarithms
print("log(100, 10):", math.log(100, 10))          # 2.0 (log base 10)
print("log2(1024):", math.log2(1024))              # 10.0
print("log10(1000):", math.log10(1000))            # 3.0

# Trigonometry
angle = math.radians(45)  # Convert degrees to radians
print("sin(45 degrees):", round(math.sin(angle), 4))    # 0.7071
print("cos(45 degrees):", round(math.cos(angle), 4))    # 0.7071

# Practical example: Calculate distance between two points


def distance(x1, y1, x2, y2):
    """Calculate Euclidean distance between two points."""
    return math.sqrt((x2 - x1)**2 + (y2 - y1)**2)


print("Distance (0,0) to (3,4):", distance(0, 0, 3, 4))  # 5.0

# Practical example: Area of a circle
radius = 7
area = math.pi * radius ** 2
print(f"Area of circle (r={radius}): {area:.2f}")

print()

# -------------------------------------------------------
# 3.2 random - Random number generation
# -------------------------------------------------------
# Analogy: A bag of numbered balls you draw from, or a dice you roll.

print("--- 3.2 random module ---")

# Set seed for reproducibility (same results every run)
random.seed(42)

# randint(a, b) - random integer from a to b (inclusive!)
print("randint(1, 6):", random.randint(1, 6))      # Like rolling a die

# random() - random float between 0 and 1
print("random():", round(random.random(), 4))

# uniform(a, b) - random float between a and b
print("uniform(1.0, 10.0):", round(random.uniform(1.0, 10.0), 4))

# choice(sequence) - pick one random element
colors = ["red", "green", "blue", "yellow", "purple"]
print("choice(colors):", random.choice(colors))

# choices(sequence, k=n) - pick n elements WITH replacement
print("choices(colors, k=3):", random.choices(colors, k=3))

# sample(sequence, k=n) - pick n elements WITHOUT replacement
print("sample(colors, k=3):", random.sample(colors, k=3))

# shuffle(list) - shuffle in place (modifies the list!)
deck = list(range(1, 11))
random.shuffle(deck)
print("Shuffled deck:", deck)

# Practical example: Simulate rolling two dice 5 times
print("\nDice rolls:")
for i in range(5):
    d1 = random.randint(1, 6)
    d2 = random.randint(1, 6)
    total = d1 + d2
    print(f"  Roll {i + 1}: {d1} + {d2} = {total}")

# Practical example: Generate a random password


def generate_password(length=12):
    """Generate a random password."""
    chars = string.ascii_letters + string.digits + "!@#$%&*"
    return ''.join(random.choices(chars, k=length))


print("\nRandom password:", generate_password())
print("Random password (8 chars):", generate_password(8))

print()

# -------------------------------------------------------
# 3.3 datetime - Date and time handling
# -------------------------------------------------------
# Analogy: A calendar and clock combined, with a calculator for dates.

print("--- 3.3 datetime module ---")

# Current date and time
now = datetime.datetime.now()
print("Now:", now)
print("Date only:", now.date())
print("Time only:", now.time())

# Accessing parts
print(f"Year: {now.year}, Month: {now.month}, Day: {now.day}")
print(f"Hour: {now.hour}, Minute: {now.minute}")

# Creating specific dates
birthday = datetime.date(1990, 5, 15)
print("Birthday:", birthday)

meeting = datetime.datetime(2026, 3, 20, 14, 30, 0)
print("Meeting:", meeting)

# Date arithmetic with timedelta
today = datetime.date.today()
print(f"\nToday: {today}")
print(f"7 days from now: {today + datetime.timedelta(days=7)}")
print(f"30 days ago: {today - datetime.timedelta(days=30)}")
print(f"2 weeks from now: {today + datetime.timedelta(weeks=2)}")

# Difference between dates
date1 = datetime.date(2026, 1, 1)
date2 = datetime.date(2026, 12, 31)
diff = date2 - date1
print(f"\nDays between {date1} and {date2}: {diff.days}")

# Formatting dates (strftime - "string format time")
print("\nDate formatting (strftime):")
print("  Default:", now)
print("  DD/MM/YYYY:", now.strftime("%d/%m/%Y"))
print("  Month Day, Year:", now.strftime("%B %d, %Y"))
print("  Short:", now.strftime("%b %d, %y"))
print("  With time:", now.strftime("%Y-%m-%d %H:%M:%S"))
print("  Day name:", now.strftime("%A"))

# Parsing dates (strptime - "string parse time")
date_str = "2026-03-19"
parsed = datetime.datetime.strptime(date_str, "%Y-%m-%d")
print(f"\nParsed '{date_str}' -> {parsed}")

print()

# -------------------------------------------------------
# 3.4 os - Operating system interaction
# -------------------------------------------------------
# Analogy: A remote control for your operating system / file manager.

print("--- 3.4 os module ---")

# Current working directory
cwd = os.getcwd()
print("Current directory:", cwd)

# List files in a directory
print("\nFiles in current directory:")
for item in os.listdir(cwd)[:10]:  # Show first 10
    item_path = os.path.join(cwd, item)
    item_type = "DIR " if os.path.isdir(item_path) else "FILE"
    print(f"  [{item_type}] {item}")

# Path operations (VERY important -- use os.path, never string concat!)
print("\nos.path operations:")
print("  Join:", os.path.join("users", "ali", "documents"))
print("  Exists:", os.path.exists(cwd))
print("  Is file:", os.path.isfile(__file__) if '__file__' in dir() else "N/A")
print("  Is dir:", os.path.isdir(cwd))

# Get filename and directory from a path
sample_path = "/home/user/documents/report.pdf"
print(f"\n  Path: {sample_path}")
print(f"  Basename: {os.path.basename(sample_path)}")    # report.pdf
print(f"  Dirname: {os.path.dirname(sample_path)}")      # /home/user/documents
print(f"  Split ext: {os.path.splitext(sample_path)}")   # ('/home/.../report', '.pdf')

# Environment variables
print("\nPython path (HOME):", os.environ.get("HOME", "Not set"))

print()

# -------------------------------------------------------
# 3.5 sys - System-specific parameters
# -------------------------------------------------------
# Analogy: The "About This Computer" and settings panel.

print("--- 3.5 sys module ---")

print("Python version:", sys.version)
print("Python version info:", sys.version_info[:3])
print("Platform:", sys.platform)
print("Max integer size:", sys.maxsize)
print("Recursion limit:", sys.getrecursionlimit())

# sys.path - Where Python looks for modules
print("\nModule search paths (first 5):")
for i, path in enumerate(sys.path[:5]):
    print(f"  {i}: {path}")

# sys.argv - Command line arguments
# When you run: python script.py arg1 arg2
# sys.argv = ['script.py', 'arg1', 'arg2']
print("\nCommand line args (sys.argv):", sys.argv[:3])

# sys.exit() - Exit the program (DON'T run this here!)
# sys.exit(0)   # Exit with success code
# sys.exit(1)   # Exit with error code

print()

# -------------------------------------------------------
# 3.6 json - JSON encoding/decoding
# -------------------------------------------------------
# Analogy: A translator between Python dictionaries and the universal
# JSON format used by web APIs, config files, and databases.

print("--- 3.6 json module ---")

# Python dict -> JSON string (dumps = "dump string")
python_data = {
    "name": "Ali",
    "age": 25,
    "hobbies": ["coding", "reading", "gaming"],
    "address": {
        "city": "Istanbul",
        "country": "Turkey"
    },
    "active": True,
    "score": None
}

json_string = json.dumps(python_data, indent=2)
print("Python dict -> JSON:")
print(json_string)

# JSON string -> Python dict (loads = "load string")
json_input = '{"name": "Veli", "age": 30, "skills": ["python", "sql"]}'
python_obj = json.loads(json_input)
print("\nJSON -> Python dict:")
print(python_obj)
print("Type:", type(python_obj))
print("Name:", python_obj["name"])

# Pretty printing with options
compact = json.dumps(python_data, separators=(',', ':'))
print("\nCompact JSON:", compact[:60], "...")

sorted_json = json.dumps(python_data, indent=2, sort_keys=True)
print("\nSorted keys JSON:")
print(sorted_json[:100], "...")

# Practical: Reading/Writing JSON files
# Writing:
# with open("data.json", "w") as f:
#     json.dump(python_data, f, indent=2)
#
# Reading:
# with open("data.json", "r") as f:
#     loaded_data = json.load(f)

# Note: json.dump() writes to FILE, json.dumps() returns STRING
#        json.load() reads from FILE, json.loads() reads STRING

print()

# -------------------------------------------------------
# 3.7 string - String constants and utilities
# -------------------------------------------------------
# Analogy: A reference card with all the character sets.

print("--- 3.7 string module ---")

print("ascii_letters:", string.ascii_letters)
print("ascii_lowercase:", string.ascii_lowercase)
print("ascii_uppercase:", string.ascii_uppercase)
print("digits:", string.digits)
print("punctuation:", string.punctuation)
print("whitespace repr:", repr(string.whitespace))

# Practical: Validate that a string contains only letters and digits
test_str = "Hello123"
valid = all(c in string.ascii_letters + string.digits for c in test_str)
print(f"\n'{test_str}' is alphanumeric: {valid}")

# Practical: Generate a random code
code = ''.join(random.choices(string.ascii_uppercase + string.digits, k=8))
print("Random code:", code)

print()

# -------------------------------------------------------
# 3.8 collections - Specialized container types
# -------------------------------------------------------
# Analogy: Upgraded versions of basic containers with superpowers.

print("--- 3.8 collections module ---")

# Counter - Count occurrences of elements (like a tally counter)
print("Counter:")
words = "the cat sat on the mat the cat ate the rat".split()
word_count = collections.Counter(words)
print("  Word counts:", dict(word_count))
print("  Most common 3:", word_count.most_common(3))

votes = ["Alice", "Bob", "Alice", "Charlie", "Alice", "Bob"]
vote_count = collections.Counter(votes)
print("  Votes:", dict(vote_count))
print("  Winner:", vote_count.most_common(1)[0])

print()

# defaultdict - Dictionary with default values for missing keys
print("defaultdict:")
# Regular dict raises KeyError for missing keys.
# defaultdict creates a default value automatically.

# Group words by their first letter
words_list = ["apple", "banana", "avocado", "cherry", "blueberry", "apricot"]
grouped = collections.defaultdict(list)
for word in words_list:
    grouped[word[0]].append(word)
print("  Grouped by first letter:", dict(grouped))

# Count without Counter
char_count = collections.defaultdict(int)
for char in "mississippi":
    char_count[char] += 1
print("  Char count:", dict(char_count))

print()

# namedtuple - Tuple with named fields (like a mini-class)
print("namedtuple:")
Point = collections.namedtuple("Point", ["x", "y"])
p = Point(3, 4)
print(f"  Point: {p}")
print(f"  x={p.x}, y={p.y}")
print(f"  Distance from origin: {math.sqrt(p.x**2 + p.y**2)}")

Student = collections.namedtuple("Student", ["name", "age", "grade"])
s = Student("Ali", 20, "A")
print(f"  Student: {s.name}, age {s.age}, grade {s.grade}")

print()

# deque - Double-ended queue (fast append/pop from both ends)
print("deque:")
# Analogy: A line (queue) where you can add/remove from BOTH ends.
dq = collections.deque([1, 2, 3, 4, 5])
print("  Initial:", dq)
dq.appendleft(0)    # Add to left
dq.append(6)        # Add to right
print("  After appendleft(0) and append(6):", dq)
dq.popleft()         # Remove from left
dq.pop()             # Remove from right
print("  After popleft() and pop():", dq)

# deque with maxlen (fixed-size buffer)
recent = collections.deque(maxlen=3)
for item in ["a", "b", "c", "d", "e"]:
    recent.append(item)
    print(f"  After adding '{item}': {list(recent)}")

print()

# -------------------------------------------------------
# 3.9 itertools - Iterator building blocks
# -------------------------------------------------------
# Analogy: Advanced tools for creating complex loops and combinations.

print("--- 3.9 itertools module ---")

# product - Cartesian product (all possible combinations)
print("product - All combinations:")
colors_it = ["red", "blue"]
sizes = ["S", "M", "L"]
combinations_prod = list(itertools.product(colors_it, sizes))
print(f"  {len(combinations_prod)} combos:", combinations_prod)

# permutations - All possible orderings
print("\npermutations of 'ABC':")
perms = list(itertools.permutations("ABC", 2))
print(f"  {len(perms)} orderings:", perms)

# combinations - All possible selections (order doesn't matter)
print("\ncombinations of [1,2,3,4] choose 2:")
combos = list(itertools.combinations([1, 2, 3, 4], 2))
print(f"  {len(combos)} selections:", combos)

# chain - Combine multiple iterables into one
print("\nchain - Flatten multiple lists:")
list1 = [1, 2, 3]
list2 = [4, 5, 6]
list3 = [7, 8, 9]
chained = list(itertools.chain(list1, list2, list3))
print(f"  {chained}")

# count - Infinite counter
print("\ncount - First 5 values starting at 10, step 3:")
counter = itertools.count(start=10, step=3)
first_five = [next(counter) for _ in range(5)]
print(f"  {first_five}")

# cycle - Infinite cycling through elements
print("\ncycle - First 7 elements cycling through 'RGB':")
cycler = itertools.cycle("RGB")
first_seven = [next(cycler) for _ in range(7)]
print(f"  {first_seven}")

print()

# -------------------------------------------------------
# 3.10 functools - Higher-order functions
# -------------------------------------------------------
# Analogy: Tools that modify or enhance other functions.

print("--- 3.10 functools module ---")

# reduce - Apply function cumulatively to reduce iterable to single value
print("reduce:")
# Sum 1 to 10 using reduce
total = functools.reduce(lambda a, b: a + b, range(1, 11))
print(f"  Sum of 1 to 10: {total}")

# Find maximum using reduce
nums = [3, 7, 1, 9, 4, 6]
maximum = functools.reduce(lambda a, b: a if a > b else b, nums)
print(f"  Max of {nums}: {maximum}")

# Product of all elements
product = functools.reduce(lambda a, b: a * b, [1, 2, 3, 4, 5])
print(f"  Product of [1,2,3,4,5]: {product}")

print()

# lru_cache - Memoization (caching function results)
print("lru_cache (memoization):")


@functools.lru_cache(maxsize=128)
def fibonacci(n):
    """Calculate nth Fibonacci number (with caching)."""
    if n < 2:
        return n
    return fibonacci(n - 1) + fibonacci(n - 2)


# Without caching, fib(100) would take FOREVER (exponential time).
# With caching, it's instant!
start_time = time.time()
result = fibonacci(100)
elapsed = time.time() - start_time
print(f"  fibonacci(100) = {result}")
print(f"  Computed in {elapsed:.6f} seconds (cached!)")
print(f"  Cache info: {fibonacci.cache_info()}")

print()

# partial - Create a new function with some arguments pre-filled
print("partial:")


def power(base, exponent):
    """Raise base to exponent."""
    return base ** exponent


square = functools.partial(power, exponent=2)
cube = functools.partial(power, exponent=3)

print(f"  square(5): {square(5)}")      # 25
print(f"  cube(5): {cube(5)}")          # 125
print(f"  square(12): {square(12)}")    # 144

print()

# -------------------------------------------------------
# 3.11 statistics - Statistical functions
# -------------------------------------------------------
# Analogy: A statistics textbook with all formulas built in.

print("--- 3.11 statistics module ---")

data = [4, 8, 6, 5, 3, 7, 9, 2, 8, 6, 5, 7]
print(f"Data: {data}")
print(f"  Mean (average): {statistics.mean(data)}")
print(f"  Median (middle): {statistics.median(data)}")
print(f"  Mode (most common): {statistics.mode(data)}")
print(f"  Std deviation: {statistics.stdev(data):.4f}")
print(f"  Variance: {statistics.variance(data):.4f}")

# Practical: Student grades analysis
grades = [85, 92, 78, 95, 88, 72, 90, 85, 96, 80]
print(f"\nStudent grades: {grades}")
print(f"  Average grade: {statistics.mean(grades):.1f}")
print(f"  Median grade: {statistics.median(grades):.1f}")
print(f"  Highest: {max(grades)}")
print(f"  Lowest: {min(grades)}")
print(f"  Spread (stdev): {statistics.stdev(grades):.1f}")

print()


# ============================================================================
# SECTION 4: CREATING YOUR OWN MODULES
# ============================================================================

print("=" * 60)
print("SECTION 4: Creating Your Own Modules")
print("=" * 60)
print()

# Creating a module is dead simple: just save a .py file!
#
# Example: Create a file called "myutils.py" with:
#
# --- myutils.py ---
# def greet(name):
#     return f"Hello, {name}!"
#
# def add(a, b):
#     return a + b
#
# PI = 3.14159
# ---
#
# Then in another file:
# import myutils
# print(myutils.greet("Ali"))    # "Hello, Ali!"
# print(myutils.add(2, 3))      # 5
# print(myutils.PI)              # 3.14159

# -------------------------------------------------------
# __name__ == "__main__" explained
# -------------------------------------------------------
#
# This is one of the most important Python idioms. Here's what it means:
#
# Every Python file has a special variable called __name__.
# - When you RUN the file directly: __name__ is set to "__main__"
# - When you IMPORT the file as a module: __name__ is set to the filename
#
# WHY does this matter?
# Sometimes you want code to run ONLY when the file is executed directly,
# NOT when it's imported.
#
# Real-world analogy:
# Think of a Swiss Army knife. When you USE IT DIRECTLY, you open all
# the tools. When someone BORROWS a single tool (imports), they only
# get that specific tool -- not the whole demo.

print("Current __name__:", __name__)

# Pattern used in almost every Python file:
# if __name__ == "__main__":
#     # This code runs ONLY when you execute this file directly
#     # It does NOT run when someone imports this file
#     print("Running as main script!")
#     run_tests()
#     demonstrate_features()

# Example of a well-structured module:
# --- calculator.py ---
# def add(a, b):
#     return a + b
#
# def subtract(a, b):
#     return a - b
#
# def multiply(a, b):
#     return a * b
#
# def divide(a, b):
#     if b == 0:
#         raise ValueError("Cannot divide by zero!")
#     return a / b
#
# if __name__ == "__main__":
#     # Test our functions (only runs when executing calculator.py directly)
#     print("Testing calculator module:")
#     print(f"add(2, 3) = {add(2, 3)}")
#     print(f"subtract(10, 4) = {subtract(10, 4)}")
#     print(f"multiply(3, 5) = {multiply(3, 5)}")
#     print(f"divide(15, 3) = {divide(15, 3)}")
# ---

print()

# -------------------------------------------------------
# Module Search Path
# -------------------------------------------------------
# When you write "import mymodule", Python looks in these places (in order):
# 1. Current directory
# 2. PYTHONPATH environment variable directories
# 3. Standard library directories
# 4. Site-packages (where pip installs packages)

print("Python module search path (sys.path):")
for i, p in enumerate(sys.path[:6]):
    label = ""
    if i == 0:
        label = " <-- current/script directory"
    print(f"  {i}: {p}{label}")

print()

# -------------------------------------------------------
# Reloading modules
# -------------------------------------------------------
# If you change a module's code while your program is running,
# Python won't automatically pick up the changes. You need to reload:
#
# import importlib
# importlib.reload(mymodule)
#
# This is mainly useful during development/debugging.

print("To reload a module during development:")
print("  import importlib")
print("  importlib.reload(module_name)")

print()


# ============================================================================
# SECTION 5: PACKAGES
# ============================================================================

print("=" * 60)
print("SECTION 5: Packages")
print("=" * 60)
print()

# A PACKAGE is a folder/directory containing Python modules.
# It MUST contain an __init__.py file (can be empty).
#
# Think of it like this:
# - Module = a single .py file (one tool)
# - Package = a folder of .py files (a toolbox of tools)
#
# Real-world analogy: A FILING CABINET.
# The cabinet (package) has drawers (sub-packages), and each
# drawer contains folders (modules) with documents (functions/classes).

# Example package structure:
# myproject/
#     __init__.py          <-- Makes myproject a package
#     utils.py             <-- A module
#     config.py            <-- Another module
#     database/
#         __init__.py      <-- Makes database a sub-package
#         connection.py    <-- A module in the sub-package
#         queries.py       <-- Another module

# How you'd import from this structure:
# import myproject.utils
# from myproject.utils import some_function
# from myproject.database.connection import connect

# -------------------------------------------------------
# __init__.py explained
# -------------------------------------------------------
# This file tells Python "this folder is a package."
# It runs when the package is imported.
# It can be empty, or it can contain:
# - Package-level variables
# - Import shortcuts
# - Package initialization code

# Example __init__.py that provides shortcuts:
# --- myproject/__init__.py ---
# from .utils import helper_function
# from .config import SETTINGS
# __version__ = "1.0.0"
# ---
#
# Now users can do:
# from myproject import helper_function  (instead of myproject.utils.helper_function)

print("Package Structure Example:")
print("""
    mypackage/
        __init__.py       # Makes it a package (can be empty)
        module_a.py       # import mypackage.module_a
        module_b.py       # from mypackage import module_b
        subpackage/
            __init__.py   # Makes subpackage a package too
            module_c.py   # from mypackage.subpackage import module_c
""")

# -------------------------------------------------------
# Relative vs Absolute Imports
# -------------------------------------------------------
# Inside a package, you have two ways to import:
#
# ABSOLUTE imports (recommended):
#   from mypackage.utils import helper
#
# RELATIVE imports (within the same package):
#   from .utils import helper          # Same directory
#   from ..other_module import func    # Parent directory
#   from .subpackage import module_c   # Sub-directory
#
# The dot (.) means "current package"
# Two dots (..) means "parent package"

print("Absolute vs Relative Imports:")
print("  Absolute: from mypackage.utils import helper")
print("  Relative: from .utils import helper (within same package)")
print("  Parent:   from ..other import func (from parent package)")
print()
print("  RECOMMENDATION: Use absolute imports when possible.")
print("  They are clearer and less error-prone.")

print()

# -------------------------------------------------------
# Real-world package example: os module
# -------------------------------------------------------
# The 'os' module is actually a package with sub-modules:
print("os module is a package! os.path is a sub-module.")
print("  os.path.join:", os.path.join("a", "b", "c"))
print("  os.path.exists('.'):", os.path.exists("."))

print()


# ============================================================================
# SECTION 6: INSTALLING THIRD-PARTY PACKAGES
# ============================================================================

print("=" * 60)
print("SECTION 6: Installing Third-Party Packages")
print("=" * 60)
print()

# Python's standard library is powerful, but sometimes you need more.
# The Python Package Index (PyPI) at pypi.org has over 400,000 packages!

# -------------------------------------------------------
# pip - Python's package installer
# -------------------------------------------------------
# pip comes with Python. You use it from the COMMAND LINE (not Python).

print("pip commands (run in terminal, NOT in Python):")
print()
print("  Install a package:")
print("    pip install requests")
print("    pip install numpy pandas matplotlib")
print()
print("  Install a specific version:")
print("    pip install requests==2.28.0")
print("    pip install 'requests>=2.25,<3.0'")
print()
print("  Upgrade a package:")
print("    pip install --upgrade requests")
print()
print("  Uninstall a package:")
print("    pip uninstall requests")
print()
print("  List installed packages:")
print("    pip list")
print()
print("  Show package details:")
print("    pip show requests")
print()

# -------------------------------------------------------
# requirements.txt - Dependency management
# -------------------------------------------------------
# A text file listing all packages your project needs.
# This is how you share your project's dependencies.

print("requirements.txt:")
print("  Create from current environment:")
print("    pip freeze > requirements.txt")
print()
print("  Install from requirements.txt:")
print("    pip install -r requirements.txt")
print()
print("  Example requirements.txt content:")
print("    requests==2.31.0")
print("    numpy>=1.24.0")
print("    pandas>=2.0.0")
print("    flask==3.0.0")
print()

# -------------------------------------------------------
# Virtual Environments - VERY IMPORTANT
# -------------------------------------------------------
# A virtual environment is an isolated Python environment for each project.
#
# Real-world analogy: Imagine you're a chef working on two recipes.
# One needs salt version 1.0, the other needs salt version 2.0.
# A virtual environment is like having separate kitchens for each recipe.
# Each kitchen has its own pantry with the exact ingredients needed.
#
# WHY? Because different projects may need different package versions.
# Project A needs requests 2.25, Project B needs requests 2.31.
# Without virtual environments, they'd conflict!

print("Virtual Environments (venv):")
print()
print("  Create a virtual environment:")
print("    python -m venv myenv")
print()
print("  Activate it:")
print("    macOS/Linux:  source myenv/bin/activate")
print("    Windows:      myenv\\Scripts\\activate")
print()
print("  Your prompt changes to show the active env:")
print("    (myenv) $ ")
print()
print("  Install packages (goes into the virtual env only):")
print("    (myenv) $ pip install requests")
print()
print("  Deactivate when done:")
print("    (myenv) $ deactivate")
print()
print("  BEST PRACTICE: Create a new venv for EVERY project!")
print("  BEST PRACTICE: Add 'myenv/' to .gitignore")
print()

# -------------------------------------------------------
# Popular Third-Party Packages
# -------------------------------------------------------

print("Popular Third-Party Packages:")
print()
print("  WEB:")
print("    requests    - HTTP requests (API calls, web scraping)")
print("    flask       - Lightweight web framework")
print("    django      - Full-featured web framework")
print("    fastapi     - Modern async web framework")
print()
print("  DATA SCIENCE:")
print("    numpy       - Numerical computing (arrays, math)")
print("    pandas      - Data analysis (DataFrames, CSV, Excel)")
print("    matplotlib  - Data visualization (charts, graphs)")
print("    scipy       - Scientific computing")
print("    scikit-learn- Machine learning")
print()
print("  UTILITIES:")
print("    pillow      - Image processing")
print("    beautifulsoup4 - HTML/XML parsing")
print("    pytest      - Testing framework")
print("    black       - Code formatter")
print("    rich        - Beautiful terminal output")
print()

# -------------------------------------------------------
# Quick demo: What using a third-party package looks like
# -------------------------------------------------------
# (We won't actually import these since they may not be installed)

print("Example: Using the 'requests' library to call a web API:")
print("""
    import requests

    # Make a GET request
    response = requests.get("https://api.github.com/users/python")
    data = response.json()

    print(f"Name: {data['name']}")
    print(f"Public repos: {data['public_repos']}")
    print(f"Followers: {data['followers']}")
""")

print("Example: Using 'numpy' for fast math:")
print("""
    import numpy as np

    # Create an array and do math on all elements at once
    arr = np.array([1, 2, 3, 4, 5])
    print(arr * 2)        # [2, 4, 6, 8, 10]
    print(arr.mean())     # 3.0
    print(arr.std())      # 1.414...
""")

print()


# ============================================================================
# SECTION 7: EXERCISES
# ============================================================================

print("=" * 60)
print("EXERCISES")
print("=" * 60)
print()

# -------------------------------------------------------
# Exercise 1: Explore a Module
# -------------------------------------------------------
# List all public functions/constants in the 'string' module.
# Then print the total count.

print("Exercise 1 - Exploring the string module:")
string_public = [item for item in dir(string) if not item.startswith('_')]
print(f"  Public items ({len(string_public)}):", string_public)

print()

# -------------------------------------------------------
# Exercise 2: Random Lottery Numbers
# -------------------------------------------------------
# Generate 6 unique random numbers between 1 and 49 (like a lottery).
# Sort them and display.

print("Exercise 2 - Lottery Numbers:")
lottery = sorted(random.sample(range(1, 50), 6))
print(f"  Your lucky numbers: {lottery}")

print()

# -------------------------------------------------------
# Exercise 3: Date Calculator
# -------------------------------------------------------
# Calculate how many days until New Year 2027.
# Also calculate what day of the week January 1, 2027 falls on.

print("Exercise 3 - Date Calculator:")
today_ex3 = datetime.date.today()
new_year = datetime.date(2027, 1, 1)
days_until = (new_year - today_ex3).days
day_name = new_year.strftime("%A")
print(f"  Today: {today_ex3}")
print(f"  Days until New Year 2027: {days_until}")
print(f"  January 1, 2027 is a: {day_name}")

print()

# -------------------------------------------------------
# Exercise 4: Word Frequency Counter
# -------------------------------------------------------
# Count the frequency of each word in the sentence below.
# Print the top 3 most common words.

text = (
    "python is great and python is fun and python is powerful "
    "and learning python is the best way to learn programming"
)

print("Exercise 4 - Word Frequency:")
word_freq = collections.Counter(text.split())
print(f"  All words: {dict(word_freq)}")
print(f"  Top 3 most common: {word_freq.most_common(3)}")

print()

# -------------------------------------------------------
# Exercise 5: JSON Data Processing
# -------------------------------------------------------
# Parse the following JSON string, extract the names of all students
# who scored above 80, and create a new JSON string with just
# those students.

students_json = '''
{
    "class": "Python 101",
    "students": [
        {"name": "Ali", "score": 92},
        {"name": "Veli", "score": 65},
        {"name": "Ayse", "score": 88},
        {"name": "Fatma", "score": 45},
        {"name": "Mehmet", "score": 78},
        {"name": "Zeynep", "score": 95},
        {"name": "Can", "score": 82}
    ]
}
'''

print("Exercise 5 - JSON Processing:")
data_ex5 = json.loads(students_json)
high_scorers = [
    s for s in data_ex5["students"]
    if s["score"] > 80
]
result_json = json.dumps(
    {"class": data_ex5["class"], "high_scorers": high_scorers},
    indent=2
)
print("  Students scoring above 80:")
for s in high_scorers:
    print(f"    {s['name']}: {s['score']}")
print(f"\n  Result JSON:\n{result_json}")

print()
print("=" * 60)
print("Congratulations! You've completed the Modules & Packages lesson!")
print("=" * 60)
