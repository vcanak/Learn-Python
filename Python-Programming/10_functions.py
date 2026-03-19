# ============================================================================
#                          FUNCTIONS IN PYTHON
# ============================================================================
# A function is a reusable block of code that performs a specific task.
# Functions help us:
#   - Avoid repeating code (DRY: Don't Repeat Yourself)
#   - Organize code into logical pieces
#   - Make code easier to read and debug
#
# Syntax:
#   def function_name(parameters):
#       """docstring (optional)"""
#       code block
#       return value  (optional)
#
# REAL-WORLD ANALOGY:
# A function is like a recipe. You give it ingredients (parameters),
# it follows a set of steps (code block), and it produces a dish (return
# value). Once you write the recipe, you can use it over and over without
# rewriting the steps each time.
#
# WHY DO FUNCTIONS MATTER?
# Without functions, a 1000-line program would be one giant block of code.
# With functions, you break it into small, named, testable pieces.
# This is the foundation of ALL good software design.
#
# NAMING CONVENTIONS:
# - Use lowercase with underscores: calculate_total, get_user_input
# - Use verbs for function names: get_, set_, calculate_, is_, has_
# - DON'T use single letters (except in very short lambdas)
# - DON'T use names that shadow built-ins (don't name a function "list")
# ============================================================================

import math
import time


# ────────────────────────────────────────────────────────────────────────────
# 1. BASIC FUNCTIONS
# ────────────────────────────────────────────────────────────────────────────

# --- Example 1.1: Function with no parameters, no return ---
# The simplest type of function. It just DOES something.
def greet():
    """Simply prints a greeting."""
    print("Hello, welcome to Python!")


greet()     # calling the function

# BEGINNER TIP: Defining a function does NOT run it!
# The "def" block is just the recipe. You must CALL the function
# (using parentheses) to actually execute the code inside it.
#
# COMMON MISTAKE: Forgetting the parentheses
#   greet    # This does nothing! It just references the function object.
#   greet()  # THIS actually calls the function.


# --- Example 1.2: Function with parameters ---
# Parameters are variables listed in the function definition.
# Arguments are the actual values passed when calling.
#
# Think of parameters as empty boxes with labels.
# Arguments are the items you put INTO those boxes.
def greet_person(name):
    print(f"Hello, {name}!")


greet_person("Alice")
greet_person("Bob")

# EXTRA EXAMPLE: Function with multiple parameters


def greet_full(first_name, last_name):
    print(f"Hello, {first_name} {last_name}!")


greet_full("John", "Doe")


# --- Example 1.3: Function with return value ---
# return sends a value back to the caller.
# Without return, the function returns None.
#
# REAL-WORLD ANALOGY:
# Calling a function WITH return is like asking someone a question
# and getting an answer back.
# Calling a function WITHOUT return is like telling someone to do
# a task -- they do it, but don't report back.
def add(a, b):
    return a + b


result = add(3, 5)
print(f"3 + 5 = {result}")

# You can use the return value directly in expressions:
print(f"10 + 20 = {add(10, 20)}")
total = add(add(1, 2), add(3, 4))   # Nested calls: add(3, 7) = 10
print(f"Nested: (1+2) + (3+4) = {total}")

# IMPORTANT: Code after "return" will NEVER execute:


def demo_return():
    return 42
    print("This line will never run!")  # Unreachable code


demo_return()  # 42 is returned, but the print never happens


# --- Example 1.4: Multiple return values ---
# Python can return multiple values as a tuple.
# This is very Pythonic and used everywhere in Python code.
def min_max(numbers):
    return min(numbers), max(numbers)


low, high = min_max([4, 7, 1, 9, 3])
print(f"Min: {low}, Max: {high}")

# EXTRA EXAMPLE: Returning more information


def analyze_text(text):
    """Return multiple statistics about a text."""
    words = text.split()
    return len(words), len(text), len(set(words))


word_count, char_count, unique_count = analyze_text("to be or not to be")
print(f"Words: {word_count}, Chars: {char_count}, Unique: {unique_count}")

# What's actually happening: the function returns a TUPLE
result_tuple = min_max([4, 7, 1, 9, 3])
print(f"Return type: {type(result_tuple)}, Value: {result_tuple}")


# --- Example 1.5: Early return ---
# You can use return to exit a function early based on a condition.
# This avoids deeply nested if-else blocks.


def divide(a, b):
    """Divide a by b, returning None if b is zero."""
    if b == 0:
        print("Error: Cannot divide by zero!")
        return None        # Exit early
    return a / b


print(f"\n10 / 3 = {divide(10, 3)}")
print(f"10 / 0 = {divide(10, 0)}")

# WHY early return matters:
# Instead of:
#   def func():
#       if valid:
#           if more_valid:
#               if even_more:
#                   do_work()     # Deeply nested!
#
# Use early returns:
#   def func():
#       if not valid: return
#       if not more_valid: return
#       if not even_more: return
#       do_work()                 # Clean and flat!


# ────────────────────────────────────────────────────────────────────────────
# 2. PARAMETER TYPES
# ────────────────────────────────────────────────────────────────────────────
# Python has several ways to pass arguments to functions.
# Understanding these gives you great flexibility.

# --- 2.1 Default parameters ---
# You can assign a default value. If the caller doesn't provide it,
# the default is used.
#
# RULE: Default parameters must come AFTER non-default parameters.
#   def func(a, b=5):   # OK
#   def func(a=5, b):   # SyntaxError!
def power(base, exponent=2):
    return base ** exponent


print(f"\npower(3)    = {power(3)}")       # 3^2 = 9
print(f"power(3, 3) = {power(3, 3)}")     # 3^3 = 27

# COMMON MISTAKE: Mutable default arguments!
# NEVER use a mutable object (list, dict) as a default parameter.
# BAD:
#   def append_to(item, target=[]):
#       target.append(item)
#       return target
# The default list is shared across ALL calls! It grows each time.
#
# GOOD:
#   def append_to(item, target=None):
#       if target is None:
#           target = []
#       target.append(item)
#       return target


# --- 2.2 Keyword arguments ---
# You can specify arguments by name, in any order.
# This makes function calls more readable, especially with many parameters.
def describe_pet(name, animal="dog", age=1):
    print(f"{name} is a {animal}, {age} year(s) old.")


describe_pet("Buddy")                        # uses defaults
describe_pet("Whiskers", animal="cat", age=3)  # keyword args
describe_pet(age=5, name="Max", animal="parrot")  # any order

# WHY keyword arguments matter:
# Compare these two calls:
#   create_user("Alice", True, False, 25)     # What do True and False mean?
#   create_user("Alice", active=True, admin=False, age=25)  # Clear!


# --- 2.3 *args (variable positional arguments) ---
# *args collects extra positional arguments into a TUPLE.
# Use this when you don't know how many arguments the caller will pass.
#
# The name "args" is a convention -- you could use *numbers, *items, etc.
def total(*args):
    """Sum any number of arguments."""
    print(f"  args = {args}")      # it's a tuple
    return sum(args)


print(f"\ntotal(1, 2, 3)       = {total(1, 2, 3)}")
print(f"total(10, 20, 30, 40) = {total(10, 20, 30, 40)}")

# REAL-WORLD USE: Python's own print() function uses *args!
# That's why you can write: print("a", "b", "c")  with any number of args.

# EXTRA EXAMPLE: *args with other parameters


def introduce(greeting, *names):
    """Greet multiple people."""
    for name in names:
        print(f"  {greeting}, {name}!")


introduce("Hi", "Alice", "Bob", "Charlie")


# --- 2.4 **kwargs (variable keyword arguments) ---
# **kwargs collects extra keyword arguments into a DICTIONARY.
# Use this when you want to accept arbitrary named options.
#
# The name "kwargs" is a convention -- you could use **options, etc.
def print_info(**kwargs):
    """Print any keyword arguments."""
    for key, value in kwargs.items():
        print(f"  {key}: {value}")


print("\nprint_info:")
print_info(name="Alice", age=25, city="Istanbul")

# REAL-WORLD USE: This pattern is common in configuration functions
# and when wrapping other functions.

# EXTRA EXAMPLE: Building a HTML tag with **kwargs


def make_tag(tag, text, **attributes):
    """Create an HTML tag with attributes."""
    attrs = " ".join(f'{k}="{v}"' for k, v in attributes.items())
    if attrs:
        return f"<{tag} {attrs}>{text}</{tag}>"
    return f"<{tag}>{text}</{tag}>"


print(make_tag("p", "Hello"))
print(make_tag("a", "Click me", href="https://example.com",
               target="_blank"))


# --- 2.5 Combining all parameter types ---
# Order matters: positional -> *args -> keyword defaults -> **kwargs
# This order is REQUIRED by Python's syntax.
def full_example(required, *args, option="default", **kwargs):
    print(f"  required: {required}")
    print(f"  args: {args}")
    print(f"  option: {option}")
    print(f"  kwargs: {kwargs}")


print("\nfull_example:")
full_example("hello", 1, 2, 3, option="custom", x=10, y=20)


# --- 2.6 Unpacking arguments ---
# You can "unpack" a list/tuple into positional args with *
# and a dict into keyword args with **
print("\n--- Argument Unpacking ---")


def point_distance(x1, y1, x2, y2):
    """Calculate distance between two points."""
    return math.sqrt((x2 - x1) ** 2 + (y2 - y1) ** 2)


# Instead of: point_distance(1, 2, 4, 6)
coords = [1, 2, 4, 6]
print(f"Distance: {point_distance(*coords):.2f}")

# Unpacking a dict:
params = {"x1": 1, "y1": 2, "x2": 4, "y2": 6}
print(f"Distance: {point_distance(**params):.2f}")


# ────────────────────────────────────────────────────────────────────────────
# 3. SCOPE AND LIFETIME
# ────────────────────────────────────────────────────────────────────────────
# Variables created inside a function are LOCAL -- they exist only during
# the function call and cannot be accessed outside.
#
# REAL-WORLD ANALOGY:
# Think of a function as a room in a house. Variables created in the room
# (local) only exist inside that room. The hallway (global scope) has its
# own variables that all rooms can SEE but not touch (unless given permission).
#
# SCOPE RULES (LEGB):
#   L - Local:    Variables inside the current function
#   E - Enclosing: Variables in outer (enclosing) functions
#   G - Global:   Variables at the module level
#   B - Built-in: Python's built-in names (print, len, etc.)
# Python searches in this order when you use a variable name.

# --- Example 3.1: Local vs Global ---
x = 100          # global variable


def my_func():
    x = 10       # local variable (different from global x)
    print(f"  Inside function: x = {x}")


print(f"\nGlobal x before: {x}")
my_func()
print(f"Global x after:  {x}")   # still 100, unchanged

# IMPORTANT: The local "x" and global "x" are DIFFERENT variables
# that happen to share the same name. Changing one does NOT affect
# the other.


# --- Example 3.2: Using global keyword ---
# You can modify a global variable with the 'global' keyword,
# but this is generally discouraged. Prefer passing values and returning.
#
# WHY IS 'global' DISCOURAGED?
# - It creates hidden dependencies between functions
# - It makes code harder to test and debug
# - It can lead to unexpected side effects
# Instead, pass data IN as parameters and get data OUT via return.
counter = 0


def increment():
    global counter
    counter += 1


increment()
increment()
print(f"\nGlobal counter: {counter}")   # 2

# BETTER APPROACH (without global):


def increment_v2(current_count):
    """Return the incremented count instead of modifying global state."""
    return current_count + 1


my_counter = 0
my_counter = increment_v2(my_counter)
my_counter = increment_v2(my_counter)
print(f"Counter (no global): {my_counter}")   # 2


# --- Example 3.3: Enclosing scope (closures) ---
# A nested function can access variables from its enclosing function.
# This is called a "closure" and is a powerful concept.
print("\n--- Closures ---")


def outer():
    message = "Hello from outer!"

    def inner():
        print(f"  {message}")   # Accesses 'message' from enclosing scope

    inner()


outer()

# The inner function "closes over" the outer variable -- hence "closure".


# ────────────────────────────────────────────────────────────────────────────
# 4. LAMBDA FUNCTIONS (ANONYMOUS FUNCTIONS)
# ────────────────────────────────────────────────────────────────────────────
# A lambda is a small, one-line function without a name.
# Syntax: lambda parameters: expression
# Useful for short operations, especially with sorted(), map(), filter().
#
# WHEN TO USE LAMBDA:
# - For simple, one-line operations passed to other functions
# - When defining a full function would be overkill
#
# WHEN NOT TO USE LAMBDA:
# - When the logic is complex (use a regular function instead)
# - When you need multiple lines or statements
# - When you want to reuse the function in multiple places

print("\n--- Lambda Functions ---")

# Regular function vs lambda -- both do the same thing:


def square(x):
    return x ** 2


square_lambda = lambda x: x ** 2  # noqa: E731

print(f"square(5):        {square(5)}")
print(f"square_lambda(5): {square_lambda(5)}")

# BEGINNER NOTE: Assigning a lambda to a variable (like above) is
# discouraged by PEP 8 style guide. If you need a named function,
# use "def" instead. Lambdas are best used inline:

# Lambda with sorted()
students = [("Alice", 85), ("Bob", 92), ("Charlie", 78)]
sorted_by_grade = sorted(students, key=lambda s: s[1], reverse=True)
print(f"Sorted by grade: {sorted_by_grade}")

# Same thing with a regular function (more readable for beginners):


def get_grade(student_tuple):
    return student_tuple[1]


sorted_by_grade_v2 = sorted(students, key=get_grade, reverse=True)
print(f"Sorted (with def): {sorted_by_grade_v2}")

# Lambda with map() -- apply function to every element
nums = [1, 2, 3, 4, 5]
cubed = list(map(lambda x: x ** 3, nums))
print(f"Cubed: {cubed}")

# You can also do this with a list comprehension (often preferred):
cubed_v2 = [x ** 3 for x in nums]
print(f"Cubed (comprehension): {cubed_v2}")

# Lambda with filter() -- keep elements where function returns True
evens = list(filter(lambda x: x % 2 == 0, range(1, 11)))
print(f"Evens: {evens}")

# Comprehension alternative:
evens_v2 = [x for x in range(1, 11) if x % 2 == 0]
print(f"Evens (comprehension): {evens_v2}")

# EXTRA EXAMPLE: Lambda with multiple arguments
multiply = lambda x, y: x * y  # noqa: E731
print(f"3 * 4 = {multiply(3, 4)}")

# EXTRA EXAMPLE: Sorting a dictionary by value
prices = {"apple": 1.50, "banana": 0.75, "cherry": 3.00}
cheapest_first = sorted(prices.items(), key=lambda item: item[1])
print(f"Cheapest first: {cheapest_first}")


# ────────────────────────────────────────────────────────────────────────────
# 5. HIGHER-ORDER FUNCTIONS
# ────────────────────────────────────────────────────────────────────────────
# Functions that take other functions as arguments or return functions.
#
# WHY DOES THIS MATTER?
# This is one of the most powerful ideas in programming. It lets you
# write flexible, reusable code. Instead of writing separate functions
# for "add", "subtract", "multiply", you write ONE function that
# accepts the operation as a parameter.

print("\n--- Higher-Order Functions ---")


def apply_operation(func, a, b):
    """Takes a function and two numbers, applies the function."""
    return func(a, b)


print(f"apply_operation(add, 3, 4) = {apply_operation(add, 3, 4)}")
print(f"With lambda multiply: "
      f"{apply_operation(lambda a, b: a * b, 3, 4)}")

# EXTRA EXAMPLE: Apply a list of operations
operations = [
    ("add", lambda a, b: a + b),
    ("subtract", lambda a, b: a - b),
    ("multiply", lambda a, b: a * b),
]
for name, op in operations:
    print(f"  {name}(10, 3) = {op(10, 3)}")


# --- Returning a function ---
# A function can CREATE and RETURN another function.
# This is called a "factory function" or "closure".
def create_multiplier(factor):
    """Returns a function that multiplies by the given factor."""
    def multiplier(x):
        return x * factor
    return multiplier


double = create_multiplier(2)
triple = create_multiplier(3)
print(f"double(5) = {double(5)}")    # 10
print(f"triple(5) = {triple(5)}")    # 15

# HOW THIS WORKS:
# create_multiplier(2) returns a function that remembers factor=2
# When you call double(5), it computes 5 * 2 = 10
# Each returned function has its own "remembered" factor value.

# EXTRA EXAMPLE: Function that creates a greeting function


def create_greeter(language):
    """Return a greeting function for the specified language."""
    greetings = {
        "en": "Hello",
        "es": "Hola",
        "fr": "Bonjour",
        "tr": "Merhaba"
    }

    def greeter(name):
        word = greetings.get(language, "Hello")
        return f"{word}, {name}!"

    return greeter


greet_en = create_greeter("en")
greet_tr = create_greeter("tr")
print(f"\n{greet_en('Alice')}")
print(f"{greet_tr('Ali')}")


# ────────────────────────────────────────────────────────────────────────────
# 6. RECURSION
# ────────────────────────────────────────────────────────────────────────────
# A function that calls itself. Must have a BASE CASE to stop.
#
# REAL-WORLD ANALOGY:
# Imagine Russian nesting dolls (matryoshka). You open a doll, find a
# smaller one inside, open that, find an even smaller one... until you
# reach the tiniest doll (base case) that can't be opened.
#
# EVERY recursive function needs:
#   1. BASE CASE: When to STOP (prevents infinite recursion)
#   2. RECURSIVE CASE: The function calls itself with a SMALLER problem
#   3. PROGRESS: Each call must move TOWARD the base case
#
# WARNING: Python has a default recursion limit of 1000. For very
# deep recursion, use an iterative (loop) approach instead.

print("\n--- Recursion ---")


def factorial(n):
    """Calculate n! recursively."""
    if n <= 1:           # base case
        return 1
    return n * factorial(n - 1)    # recursive case


print(f"5! = {factorial(5)}")    # 120

# LET'S TRACE THROUGH factorial(5):
#   factorial(5) = 5 * factorial(4)
#   factorial(4) = 4 * factorial(3)
#   factorial(3) = 3 * factorial(2)
#   factorial(2) = 2 * factorial(1)
#   factorial(1) = 1               <- base case!
#   Now we "unwind": 2*1=2, 3*2=6, 4*6=24, 5*24=120

# ALTERNATIVE: Iterative approach (often faster, no recursion limit)


def factorial_iterative(n):
    """Calculate n! using a loop."""
    result = 1
    for i in range(2, n + 1):
        result *= i
    return result


print(f"5! (iterative) = {factorial_iterative(5)}")


# Fibonacci sequence: 0, 1, 1, 2, 3, 5, 8, 13, ...
# Each number is the sum of the two before it.


def fibonacci(n):
    """Return the nth Fibonacci number."""
    if n <= 0:
        return 0
    if n == 1:
        return 1
    return fibonacci(n - 1) + fibonacci(n - 2)


fib_sequence = [fibonacci(i) for i in range(10)]
print(f"Fibonacci (first 10): {fib_sequence}")

# WARNING: This naive Fibonacci is VERY slow for large n because it
# recalculates the same values many times. For n=30, it makes over
# 2 million function calls!
#
# BETTER APPROACH: Use memoization (caching) to remember results:


def fibonacci_memo(n, cache=None):
    """Fibonacci with memoization -- much faster!"""
    if cache is None:
        cache = {}
    if n in cache:
        return cache[n]
    if n <= 0:
        return 0
    if n == 1:
        return 1
    cache[n] = (fibonacci_memo(n - 1, cache)
                + fibonacci_memo(n - 2, cache))
    return cache[n]


print(f"Fibonacci(30) with memo: {fibonacci_memo(30)}")
# This returns instantly, while the naive version would take seconds!

# EXTRA EXAMPLE: Recursive sum of a list


def recursive_sum(lst):
    """Sum all elements in a list recursively."""
    if not lst:          # base case: empty list
        return 0
    return lst[0] + recursive_sum(lst[1:])   # first + sum of rest


print(f"Recursive sum [1,2,3,4,5]: {recursive_sum([1, 2, 3, 4, 5])}")


# ────────────────────────────────────────────────────────────────────────────
# 7. DOCSTRINGS AND TYPE HINTS
# ────────────────────────────────────────────────────────────────────────────
# Docstrings document what a function does. Type hints show expected types.
#
# WHY BOTHER WITH DOCUMENTATION?
# - Your future self will thank you (you WILL forget what your code does)
# - Other developers need to understand your functions
# - IDEs use docstrings and type hints for autocomplete and error checking
# - Tools can auto-generate documentation from docstrings
#
# TYPE HINTS:
# Type hints don't enforce types at runtime -- Python is still dynamically
# typed. They are DOCUMENTATION that helps tools and developers.

def calculate_bmi(weight: float, height: float) -> float:
    """
    Calculate Body Mass Index.

    Args:
        weight: Weight in kilograms.
        height: Height in meters.

    Returns:
        BMI value as a float.
    """
    return weight / (height ** 2)


print(f"\nBMI: {calculate_bmi(75, 1.80):.1f}")
print(f"Docstring: {calculate_bmi.__doc__[:40]}...")

# EXTRA EXAMPLE: More type hint examples


def greet_many(names: list[str], uppercase: bool = False) -> str:
    """Join names into a greeting string."""
    joined = ", ".join(names)
    if uppercase:
        joined = joined.upper()
    return f"Hello {joined}!"


print(greet_many(["Alice", "Bob"]))
print(greet_many(["Alice", "Bob"], uppercase=True))

# Common type hints:
#   int, float, str, bool           -- basic types
#   list[int]                       -- list of integers
#   dict[str, int]                  -- dict with string keys, int values
#   tuple[int, str]                 -- tuple with specific types
#   Optional[int]  (or int | None)  -- could be int or None


# ────────────────────────────────────────────────────────────────────────────
# 8. DECORATORS
# ────────────────────────────────────────────────────────────────────────────
# A decorator is a function that wraps another function to add behavior.
# This is a powerful pattern used extensively in Python frameworks
# (Flask, Django, FastAPI, etc.)
#
# REAL-WORLD ANALOGY:
# A decorator is like gift wrapping. The gift (original function) stays
# the same, but you add a layer around it (the wrapper) that provides
# something extra (logging, timing, authentication, etc.)

print("\n--- Decorators ---")


def log_calls(func):
    """Decorator that logs when a function is called."""
    def wrapper(*args, **kwargs):
        print(f"  [LOG] Calling {func.__name__}"
              f"(args={args}, kwargs={kwargs})")
        result = func(*args, **kwargs)
        print(f"  [LOG] {func.__name__} returned {result}")
        return result
    return wrapper


@log_calls
def multiply(a, b):
    return a * b


# When we call multiply, the decorator adds logging automatically:
multiply(3, 4)

# The @log_calls syntax is equivalent to:
#   multiply = log_calls(multiply)
# The @ symbol is just syntactic sugar (a shortcut).

# EXTRA EXAMPLE: A practical decorator that validates input


def require_positive(func):
    """Decorator that ensures all numeric arguments are positive."""
    def wrapper(*args, **kwargs):
        for arg in args:
            if isinstance(arg, (int, float)) and arg < 0:
                raise ValueError(
                    f"Negative value {arg} not allowed "
                    f"in {func.__name__}!"
                )
        return func(*args, **kwargs)
    return wrapper


@require_positive
def compute_area(width, height):
    return width * height


print(f"Area: {compute_area(5, 3)}")
try:
    compute_area(-5, 3)
except ValueError as e:
    print(f"Error caught: {e}")


# ============================================================================
#                           EXERCISES
# ============================================================================

# ╔═══════════════════════════════════════════════════════════════════════════╗
# ║ EXERCISE 1 - Temperature Converter                                       ║
# ║                                                                         ║
# ║ Write two functions:                                                     ║
# ║   celsius_to_fahrenheit(c) -> returns Fahrenheit                         ║
# ║   fahrenheit_to_celsius(f) -> returns Celsius                            ║
# ║                                                                         ║
# ║ F = C * 9/5 + 32                                                        ║
# ║ C = (F - 32) * 5/9                                                      ║
# ║                                                                         ║
# ║ Test with: 0 C, 100 C, 32 F, 212 F                                     ║
# ╚═══════════════════════════════════════════════════════════════════════════╝

print("\n" + "=" * 60)
print("EXERCISE 1 SOLUTION")
print("=" * 60)


def celsius_to_fahrenheit(c: float) -> float:
    """Convert Celsius to Fahrenheit. Formula: F = C * 9/5 + 32"""
    return c * 9 / 5 + 32


def fahrenheit_to_celsius(f: float) -> float:
    """Convert Fahrenheit to Celsius. Formula: C = (F - 32) * 5/9"""
    return (f - 32) * 5 / 9


print(f"0 C   -> {celsius_to_fahrenheit(0):.1f} F")
print(f"100 C -> {celsius_to_fahrenheit(100):.1f} F")
print(f"32 F  -> {fahrenheit_to_celsius(32):.1f} C")
print(f"212 F -> {fahrenheit_to_celsius(212):.1f} C")

# VERIFICATION: Converting back and forth should give the original value
original = 37.0
converted = fahrenheit_to_celsius(celsius_to_fahrenheit(original))
print(f"Round-trip test: {original} C -> F -> C = {converted:.1f} C")


# ╔═══════════════════════════════════════════════════════════════════════════╗
# ║ EXERCISE 2 - Password Validator                                          ║
# ║                                                                         ║
# ║ Write a function validate_password(password) that checks:                ║
# ║   - At least 8 characters long                                          ║
# ║   - Contains at least one uppercase letter                               ║
# ║   - Contains at least one lowercase letter                               ║
# ║   - Contains at least one digit                                          ║
# ║                                                                         ║
# ║ Return True if all conditions are met, False otherwise.                  ║
# ║                                                                         ║
# ║ Test: "Hello123" -> True, "hello" -> False, "HELLO123" -> False         ║
# ╚═══════════════════════════════════════════════════════════════════════════╝

print("\n" + "=" * 60)
print("EXERCISE 2 SOLUTION")
print("=" * 60)


def validate_password(password: str) -> bool:
    """
    Validate a password against security rules.

    Rules:
        - At least 8 characters long
        - Contains at least one uppercase letter
        - Contains at least one lowercase letter
        - Contains at least one digit

    Returns:
        True if all conditions are met, False otherwise.
    """
    if len(password) < 8:
        return False
    has_upper = any(c.isupper() for c in password)
    has_lower = any(c.islower() for c in password)
    has_digit = any(c.isdigit() for c in password)
    return has_upper and has_lower and has_digit


test_passwords = [
    "Hello123", "hello", "HELLO123", "Py1", "SecurePass1"
]
for pw in test_passwords:
    print(f"  '{pw}' -> {validate_password(pw)}")

# EXTRA: A version that gives detailed feedback


def validate_password_verbose(password: str) -> tuple:
    """Return (is_valid, list_of_issues)."""
    issues = []
    if len(password) < 8:
        issues.append("Must be at least 8 characters")
    if not any(c.isupper() for c in password):
        issues.append("Must contain an uppercase letter")
    if not any(c.islower() for c in password):
        issues.append("Must contain a lowercase letter")
    if not any(c.isdigit() for c in password):
        issues.append("Must contain a digit")
    return (len(issues) == 0, issues)


print("\nVerbose validation:")
is_valid, issues = validate_password_verbose("hello")
print(f"  'hello': valid={is_valid}, issues={issues}")


# ╔═══════════════════════════════════════════════════════════════════════════╗
# ║ EXERCISE 3 - Statistics Calculator                                       ║
# ║                                                                         ║
# ║ Write a function calculate_stats(*args) that accepts any number of       ║
# ║ numbers and returns a dictionary with:                                   ║
# ║   - "count", "sum", "mean", "min", "max", "range"                       ║
# ║                                                                         ║
# ║ Test: calculate_stats(10, 20, 30, 40, 50)                               ║
# ╚═══════════════════════════════════════════════════════════════════════════╝

print("\n" + "=" * 60)
print("EXERCISE 3 SOLUTION")
print("=" * 60)


def calculate_stats(*args: float) -> dict:
    """
    Calculate basic statistics for any number of numeric arguments.

    Returns a dict with count, sum, mean, min, max, and range.
    Returns an empty dict if no arguments are provided.
    """
    if not args:
        return {}
    return {
        "count": len(args),
        "sum": sum(args),
        "mean": sum(args) / len(args),
        "min": min(args),
        "max": max(args),
        "range": max(args) - min(args)
    }


stats = calculate_stats(10, 20, 30, 40, 50)
for key, value in stats.items():
    print(f"  {key}: {value}")

# Test edge case: single number
print("\nSingle number:")
single_stats = calculate_stats(42)
for key, value in single_stats.items():
    print(f"  {key}: {value}")

# Test edge case: no arguments
print(f"No args: {calculate_stats()}")


# ╔═══════════════════════════════════════════════════════════════════════════╗
# ║ EXERCISE 4 - Recursive Power                                            ║
# ║                                                                         ║
# ║ Write a recursive function my_power(base, exp) that calculates           ║
# ║ base^exp WITHOUT using ** or pow().                                      ║
# ║                                                                         ║
# ║ Hint: base^exp = base * base^(exp-1),  base^0 = 1                       ║
# ║                                                                         ║
# ║ Test: my_power(2, 10) -> 1024, my_power(3, 4) -> 81                    ║
# ╚═══════════════════════════════════════════════════════════════════════════╝

print("\n" + "=" * 60)
print("EXERCISE 4 SOLUTION")
print("=" * 60)


def my_power(base, exp):
    """
    Calculate base^exp recursively.

    Base case: anything^0 = 1
    Recursive case: base^exp = base * base^(exp-1)
    """
    if exp == 0:
        return 1
    return base * my_power(base, exp - 1)


print(f"2^10 = {my_power(2, 10)}")    # 1024
print(f"3^4  = {my_power(3, 4)}")     # 81
print(f"5^0  = {my_power(5, 0)}")     # 1

# LET'S TRACE my_power(2, 4):
#   my_power(2, 4) = 2 * my_power(2, 3)
#   my_power(2, 3) = 2 * my_power(2, 2)
#   my_power(2, 2) = 2 * my_power(2, 1)
#   my_power(2, 1) = 2 * my_power(2, 0)
#   my_power(2, 0) = 1                    <- base case!
#   Unwind: 2*1=2, 2*2=4, 2*4=8, 2*8=16
print(f"2^4  = {my_power(2, 4)}")      # 16 (verification)


# ╔═══════════════════════════════════════════════════════════════════════════╗
# ║ EXERCISE 5 - Decorator Pattern                                          ║
# ║                                                                         ║
# ║ Write a decorator function called timer that:                            ║
# ║   - Prints "Starting {function_name}..."                                 ║
# ║   - Calls the original function                                          ║
# ║   - Prints "Finished {function_name}."                                   ║
# ║   - Returns the result                                                   ║
# ║                                                                         ║
# ║ Apply it to a function that computes the sum of 1 to n.                  ║
# ╚═══════════════════════════════════════════════════════════════════════════╝

print("\n" + "=" * 60)
print("EXERCISE 5 SOLUTION")
print("=" * 60)


def timer(func):
    """
    Decorator that prints a message before and after calling a function.

    This is a simplified version. In real code, you would measure
    actual execution time using the 'time' module.
    """
    def wrapper(*args, **kwargs):
        print(f"Starting {func.__name__}...")
        result = func(*args, **kwargs)
        print(f"Finished {func.__name__}.")
        return result
    return wrapper


@timer
def sum_to_n(n):
    """Calculate the sum of numbers from 1 to n."""
    return sum(range(1, n + 1))


result = sum_to_n(100)
print(f"Sum 1 to 100 = {result}")

# You can also apply decorators manually (without @ syntax):
# sum_to_n = timer(sum_to_n)

# EXTRA: A real timing decorator (using time module imported at the top)


def time_it(func):
    """Decorator that measures actual execution time."""
    def wrapper(*args, **kwargs):
        start = time.time()
        result = func(*args, **kwargs)
        elapsed = time.time() - start
        print(f"  {func.__name__} took {elapsed:.6f} seconds")
        return result
    return wrapper


@time_it
def slow_sum(n):
    """Sum using a loop (slower than built-in sum)."""
    total = 0
    for i in range(1, n + 1):
        total += i
    return total


print(f"\nSlow sum of 1 to 1000000: {slow_sum(1_000_000)}")
