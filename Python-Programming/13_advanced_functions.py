"""
=============================================================================
LESSON 14: ADVANCED FUNCTIONS
=============================================================================
This lesson covers Python's advanced function features:
Lambda functions, *args/**kwargs, decorators, generators, and closures.

These topics form the foundation of "functional programming" and
"meta-programming" in Python. After learning these, you will be able
to use Python much more effectively.
=============================================================================
"""

import functools
import sys
import time

# ============================================================================
# SECTION 1: LAMBDA FUNCTIONS
# ============================================================================
#
# Syntax:
#   lambda argument1, argument2: expression
#
# Real-World Analogy:
#   Regular function = Writing a recipe in a cookbook.
#       It has a name, steps, and you can use it anytime.
#   Lambda = Jotting something on a sticky note.
#       No name, single-use, ideal for quick tasks.
#
# IMPORTANT RULES:
#   - A lambda can contain only ONE EXPRESSION
#   - Statements are not allowed: if/for/while/= are FORBIDDEN
#   - The result is automatically returned (no need to write return)
#   - Do NOT use lambdas for complex tasks; write a regular function
# ============================================================================

print("=" * 70)
print("SECTION 1: LAMBDA FUNCTIONS")
print("=" * 70)

# --- Example 1.1: Basic lambda ---
# Regular function:


def square_func(x):
    return x ** 2


# Lambda equivalent:
square_lambda = lambda x: x ** 2  # noqa: E731 (teaching lambda syntax)

print(f"\nRegular function: square_func(5) = {square_func(5)}")
print(f"Lambda: square_lambda(5) = {square_lambda(5)}")

# --- Example 1.2: Multiple arguments ---


def add_func(a, b):
    return a + b


add_lambda = lambda a, b: a + b  # noqa: E731 (teaching lambda syntax)

print(f"\nRegular: add_func(3, 7) = {add_func(3, 7)}")
print(f"Lambda: add_lambda(3, 7) = {add_lambda(3, 7)}")

# --- Example 1.3: Conditional expression (ternary) ---


def absolute_func(x):
    return x if x >= 0 else -x


absolute_lambda = lambda x: x if x >= 0 else -x  # noqa: E731 (teaching lambda syntax)

print(f"\nRegular: absolute_func(-7) = {absolute_func(-7)}")
print(f"Lambda: absolute_lambda(-7) = {absolute_lambda(-7)}")

# ============================================================================
# LAMBDA WITH sorted()
# ============================================================================

print("\n" + "-" * 70)
print("LAMBDA WITH sorted()")
print("-" * 70)

# --- Example 1.4: Sorting dictionaries ---
students = [
    {"name": "Ali", "grade": 85, "age": 22},
    {"name": "Ayse", "grade": 92, "age": 20},
    {"name": "Mehmet", "grade": 78, "age": 23},
    {"name": "Fatma", "grade": 95, "age": 21},
]

by_grade = sorted(students, key=lambda s: s["grade"])
print("\nBy grade (ascending):")
for s in by_grade:
    print(f"  {s['name']}: {s['grade']}")

by_grade_desc = sorted(
    students, key=lambda s: s["grade"], reverse=True
)
print("\nBy grade (descending):")
for s in by_grade_desc:
    print(f"  {s['name']}: {s['grade']}")

by_age = sorted(students, key=lambda s: s["age"])
print("\nBy age:")
for s in by_age:
    print(f"  {s['name']}: age={s['age']}")

# --- Example 1.5: Sorting a list of tuples ---
coordinates = [(3, 5), (1, 8), (7, 2), (4, 4), (2, 9)]
# Sort by the second element
by_second = sorted(coordinates, key=lambda c: c[1])
print(f"\nCoordinates: {coordinates}")
print(f"Sorted by Y: {by_second}")

# --- Example 1.6: Sorting by string length ---
words = ["apple", "pear", "banana", "grapefruit", "kiwi", "cherry"]
by_length = sorted(words, key=lambda w: len(w))
print(f"\nBy length: {by_length}")

# ============================================================================
# LAMBDA WITH map() AND filter()
# ============================================================================

print("\n" + "-" * 70)
print("LAMBDA WITH map() AND filter()")
print("-" * 70)

# --- Example 1.7: Transforming with map() ---
numbers = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]

squares = list(map(lambda x: x**2, numbers))
print(f"\nSquares (map): {squares}")

# Comprehension equivalent (generally more readable):
squares_comp = [x**2 for x in numbers]
print(f"Squares (comp): {squares_comp}")

# --- Example 1.8: map() for Celsius -> Fahrenheit ---
celsius = [0, 10, 20, 30, 40, 100]
fahrenheit = list(map(lambda c: c * 9 / 5 + 32, celsius))
print(f"\nCelsius:    {celsius}")
print(f"Fahrenheit: {fahrenheit}")

# --- Example 1.9: Filtering with filter() ---
numbers = [1, -5, 3, -8, 7, -2, 9, 0, -4, 6]

positives = list(filter(lambda x: x > 0, numbers))
print(f"\nNumbers:   {numbers}")
print(f"Positives: {positives}")

# Comprehension equivalent:
positives_comp = [x for x in numbers if x > 0]
print(f"Positives (comp): {positives_comp}")

# --- Example 1.10: Filtering strings with filter() ---
words = ["a", "Python", "is", "an", "amazing", "language"]
long_words = list(filter(lambda w: len(w) > 3, words))
print(f"\nWords with 3+ characters: {long_words}")

# --- Example 1.11: Using map() and filter() together ---
# Square the positive numbers
result = list(map(lambda x: x**2, filter(lambda x: x > 0, numbers)))
print(f"\nSquares of positives: {result}")
# Same thing with comprehension:
result_comp = [x**2 for x in numbers if x > 0]
print(f"Same (comp): {result_comp}")

# --- Things you CANNOT do inside lambda ---
print("\n--- Lambda Limitations ---")
print("You CANNOT do these inside a lambda:")
print("  - Assignment (=):       lambda x: y = x + 1  # ERROR")
print("  - for loop:             lambda x: for i in x  # ERROR")
print("  - if statement:         lambda x: if x: ...   # ERROR")
print("  - Multiple statements:  lambda: a; b          # ERROR")
print("\nBut the ternary operator WORKS:")
print("  lambda x: 'positive' if x > 0 else 'negative'  # VALID")


# ============================================================================
# SECTION 2: *args AND **kwargs
# ============================================================================
#
# *args: Accepts any number of positional arguments (as a tuple)
#
# Real-World Analogy (*args):
#   Think of a basket. You can put as many fruits as you want in it.
#   The basket can be empty, hold 1 fruit, or 100 fruits.
#   *args works exactly like that.
#
# **kwargs: Accepts any number of keyword arguments (as a dict)
#
# Real-World Analogy (**kwargs):
#   Think of an order form. A form the customer fills out however
#   they want. Like "color=red, size=L, quantity=3".
#   Which fields will come is not known in advance.
# ============================================================================

print("\n" + "=" * 70)
print("SECTION 2: *args AND **kwargs")
print("=" * 70)

# --- Example 2.1: Basic *args ---


def add_all(*args):
    """Adds all the given numbers."""
    print(f"  args type: {type(args)}, value: {args}")
    return sum(args)


print(f"\nadd_all(1, 2, 3) = {add_all(1, 2, 3)}")
print(f"add_all(10, 20) = {add_all(10, 20)}")
print(f"add_all(5) = {add_all(5)}")
print(f"add_all() = {add_all()}")


# --- Example 2.2: Computing average with *args ---
def average(*numbers):
    """Computes the average of the given numbers."""
    if not numbers:
        return 0
    return sum(numbers) / len(numbers)


print(f"\naverage(10, 20, 30) = {average(10, 20, 30)}")
print(f"average(85, 92, 78, 95) = {average(85, 92, 78, 95)}")


# --- Example 2.3: Regular argument + *args ---
def student_grade(name, *grades):
    """Computes the grade average for a student."""
    if grades:
        avg = sum(grades) / len(grades)
        print(f"  {name}: Grades={grades}, Average={avg:.1f}")
    else:
        print(f"  {name}: No grades yet")


print("\nStudent grades:")
student_grade("Ali", 85, 92, 78)
student_grade("Ayse", 90, 95)
student_grade("Mehmet")


# --- Example 2.4: Basic **kwargs ---
def print_profile(**kwargs):
    """Prints the given key-value pairs."""
    print(f"  kwargs type: {type(kwargs)}")
    for key, value in kwargs.items():
        print(f"  {key}: {value}")


print("\nprint_profile():")
print_profile(name="Ali", age=25, city="Ankara", job="Engineer")


# --- Example 2.5: Configuration with **kwargs ---
def connect_database(**settings):
    """Creates database connection settings."""
    defaults = {
        "host": "localhost",
        "port": 5432,
        "user": "admin",
        "password": "1234",
        "database": "test_db"
    }
    # User-provided values override defaults
    defaults.update(settings)
    return defaults


print("\nDefault settings:")
config1 = connect_database()
for k, v in config1.items():
    print(f"  {k}: {v}")

print("\nCustomized settings:")
config2 = connect_database(host="192.168.1.1", port=3306, database="prod_db")
for k, v in config2.items():
    print(f"  {k}: {v}")


# --- Example 2.6: *args + **kwargs together ---
def super_function(required, *args, **kwargs):
    """A function demonstrating all argument types."""
    print(f"\n  required: {required}")
    print(f"  args: {args}")
    print(f"  kwargs: {kwargs}")


print("\nsuper_function examples:")
super_function("hello")
super_function("hello", 1, 2, 3)
super_function("hello", 1, 2, color="red", size=42)

# --- ARGUMENT ORDER RULE ---
# def func(positional, *args, keyword_only, **kwargs)
#
# Order: 1) Positional  2) *args  3) Keyword-only  4) **kwargs
# This order CANNOT be changed!

print("\n--- Argument Order Rule ---")
print("def func(positional, *args, keyword_only, **kwargs)")
print("  1. Positional arguments")
print("  2. *args (extra positional)")
print("  3. Keyword-only arguments (if any)")
print("  4. **kwargs (extra key-value)")


# --- Example 2.7: Unpacking with * and ** when calling ---
def triple_add(a, b, c):
    return a + b + c


numbers_list = [10, 20, 30]
print(f"\nUnpacking list: triple_add(*[10,20,30]) = "
      f"{triple_add(*numbers_list)}")

info = {"a": 100, "b": 200, "c": 300}
print(f"Unpacking dict: triple_add(**dict) = "
      f"{triple_add(**info)}")


# --- Example 2.8: Flexible print wrapper ---
def pretty_print(*args, separator=" | ", end="\n"):
    """Prints arguments with a custom separator."""
    text = separator.join(str(a) for a in args)
    print(text, end=end)


print("\nPretty print examples:")
pretty_print("Ali", 25, "Ankara")
pretty_print("Python", "Java", "C++", separator=" <-> ")
pretty_print("Line 1", end=" ... continued\n")


# ============================================================================
# SECTION 3: DECORATORS
# ============================================================================
#
# What is a Decorator?
#   It is a function that wraps another function.
#   It extends or modifies the original function's behavior
#   without changing its code.
#
# Real-World Analogy:
#   Think of gift wrapping:
#   - The gift (original function) stays the same
#   - The wrapping paper (decorator) changes the appearance
#   - The gift is still the same gift, but its presentation differs
#
#   Or think of a security guard:
#   - You want to enter a room (call the function)
#   - The guard (decorator) checks your ID first
#   - Then lets you in (runs the function)
#   - Maybe does something on exit too (logging)
# ============================================================================

print("\n" + "=" * 70)
print("SECTION 3: DECORATORS")
print("=" * 70)

# --- Step 1: Functions are objects ---
print("\n--- Step 1: Functions are objects ---")


def greet(name):
    return f"Hello, {name}!"


# We can assign a function to a variable
my_func = greet
print(f"greet('Ali') = {greet('Ali')}")
print(f"my_func('Ali') = {my_func('Ali')}")
print(f"Same function? {greet is my_func}")

# --- Step 2: Functions can be passed as arguments ---
print("\n--- Step 2: Functions can be passed as arguments ---")


def run_function(func, value):
    """Runs the given function with the given value."""
    return func(value)


def to_upper(text):
    return text.upper()


def to_lower(text):
    return text.lower()


print(f"run_function(to_upper, 'hello') = "
      f"{run_function(to_upper, 'hello')}")
print(f"run_function(to_lower, 'HELLO') = "
      f"{run_function(to_lower, 'HELLO')}")

# --- Step 3: Defining nested functions ---
print("\n--- Step 3: Defining nested functions ---")


def outer_func():
    message = "From outer function"

    def inner_func():
        print(f"  Inner function: '{message}'")

    inner_func()


outer_func()

# --- Step 4: Closure (inner function remembering outer variables) ---
print("\n--- Step 4: Closure ---")


def multiplier_factory(factor):
    """Produces a function that multiplies by the given number."""
    def multiply(x):
        return x * factor
    return multiply


double = multiplier_factory(2)
triple = multiplier_factory(3)
times_ten = multiplier_factory(10)

print(f"double(5) = {double(5)}")
print(f"triple(5) = {triple(5)}")
print(f"times_ten(5) = {times_ten(5)}")

# --- Step 5: Putting it all together -> DECORATOR ---
print("\n--- Step 5: First Decorator ---")


def simple_decorator(func):
    """Prints a message before and after the function is called."""
    def wrapper(*args, **kwargs):
        print(f"  >> '{func.__name__}' is being called...")
        result = func(*args, **kwargs)
        print(f"  << '{func.__name__}' completed.")
        return result
    return wrapper


# Manual usage (without decorator syntax):
def say_hello(name):
    print(f"  Hello, {name}!")


say_hello_decorated = simple_decorator(say_hello)
say_hello_decorated("Ali")

# --- @ syntax (syntactic sugar) ---
print("\n--- @ Syntax ---")


@simple_decorator
def welcome(name):
    """Prints a welcome message."""
    print(f"  Welcome, {name}!")


# welcome = simple_decorator(welcome) does THE SAME THING
welcome("Ayse")


# ============================================================================
# PRACTICAL DECORATORS
# ============================================================================

print("\n" + "-" * 70)
print("PRACTICAL DECORATORS")
print("-" * 70)

# --- Example 3.1: Timer Decorator ---
print("\n--- Timer Decorator ---")


def timer(func):
    """Measures the execution time of a function."""
    @functools.wraps(func)
    def wrapper(*args, **kwargs):
        start = time.time()
        result = func(*args, **kwargs)
        end = time.time()
        elapsed = end - start
        print(f"  [{func.__name__}] took {elapsed:.6f} seconds")
        return result
    return wrapper


@timer
def slow_function():
    """A slow-running function (example)."""
    total = sum(i**2 for i in range(100000))
    return total


result = slow_function()
print(f"  Result: {result}")


# --- Example 3.2: Logger Decorator ---
print("\n--- Logger Decorator ---")


def logger(func):
    """Logs function calls."""
    @functools.wraps(func)
    def wrapper(*args, **kwargs):
        args_str = ", ".join(repr(a) for a in args)
        kwargs_str = ", ".join(
            f"{k}={v!r}" for k, v in kwargs.items()
        )
        all_args = ", ".join(filter(None, [args_str, kwargs_str]))
        print(f"  LOG: {func.__name__}({all_args})")
        result = func(*args, **kwargs)
        print(f"  LOG: {func.__name__} -> {result!r}")
        return result
    return wrapper


@logger
def rectangle_area(width, height):
    """Calculates the area of a rectangle."""
    return width * height


@logger
def greet_log(name, formal=False):
    """Returns a greeting message."""
    if formal:
        return f"Dear {name}, welcome."
    return f"Hi {name}!"


rectangle_area(5, 3)
greet_log("Ali")
greet_log("Mehmet", formal=True)


# --- Example 3.3: Retry Decorator ---
print("\n--- Retry Decorator ---")

retry_counter = {"attempt": 0}


def retry(max_attempts=3):
    """Retries the function on failure."""
    def decorator(func):
        @functools.wraps(func)
        def wrapper(*args, **kwargs):
            for attempt in range(1, max_attempts + 1):
                try:
                    return func(*args, **kwargs)
                except Exception as e:
                    print(f"  Attempt {attempt}/{max_attempts} "
                          f"failed: {e}")
                    if attempt == max_attempts:
                        print(f"  All {max_attempts} attempts failed!")
                        raise
        return wrapper
    return decorator


@retry(max_attempts=3)
def unreliable_function():
    """A function that sometimes fails."""
    retry_counter["attempt"] += 1
    if retry_counter["attempt"] < 3:
        raise ConnectionError("Could not establish connection")
    return "Success!"


try:
    result = unreliable_function()
    print(f"  Result: {result}")
except ConnectionError:
    print("  All attempts failed.")


# --- Example 3.4: Importance of functools.wraps ---
print("\n--- Importance of functools.wraps ---")


def bad_decorator(func):
    """A decorator that does NOT use wraps."""
    def wrapper(*args, **kwargs):
        return func(*args, **kwargs)
    return wrapper


def good_decorator(func):
    """A decorator that uses wraps."""
    @functools.wraps(func)
    def wrapper(*args, **kwargs):
        return func(*args, **kwargs)
    return wrapper


@bad_decorator
def example_bad():
    """This is an example function."""
    pass


@good_decorator
def example_good():
    """This is also an example function."""
    pass


print(f"Bad decorator  - func name: {example_bad.__name__}")
print(f"Bad decorator  - docstring: {example_bad.__doc__}")
print(f"Good decorator - func name: {example_good.__name__}")
print(f"Good decorator - docstring: {example_good.__doc__}")
print("\nfunctools.wraps preserves the original function's name "
      "and docstring!")


# --- Example 3.5: Stacking multiple decorators ---
print("\n--- Decorator Stacking ---")


@timer
@logger
def fibonacci(n):
    """Computes the Nth Fibonacci number."""
    if n <= 1:
        return n
    a, b = 0, 1
    for _ in range(2, n + 1):
        a, b = b, a + b
    return b


# Reading order: applied from BOTTOM to TOP
# fibonacci = timer(logger(fibonacci))
# First the logger wrapper is added, then the timer wrapper
print("fibonacci(30):")
fib_result = fibonacci(30)
print(f"  Fibonacci(30) = {fib_result}")


# ============================================================================
# SECTION 4: GENERATORS
# ============================================================================
#
# What is a Generator?
#   A special type of function that produces values one at a time.
#   A regular function returns ALL results at once (return).
#   A generator yields values one by one (yield).
#
# yield vs return:
#   return = TERMINATES the function and returns the value
#   yield  = PAUSES the function and returns the value,
#            then can resume from where it left off
#
# Real-World Analogy:
#   Regular function = A librarian dumps all books in front of you at once
#   Generator = A librarian gives you one book; when you finish, brings the next
#
#   This is a LIFESAVER for very large datasets because you do not
#   have to load all the data into memory.
# ============================================================================

print("\n" + "=" * 70)
print("SECTION 4: GENERATORS")
print("=" * 70)

# --- Example 4.1: First generator ---
print("\n--- First Generator ---")


def counter(n):
    """A generator that counts from 1 to n."""
    print("  Generator starting...")
    num = 1
    while num <= n:
        print(f"  before yield {num}")
        yield num
        print(f"  after yield {num} (resuming)")
        num += 1
    print("  Generator finished.")


gen = counter(3)
print(f"Generator object: {gen}")
print(f"Type: {type(gen)}")

print("\nnext() calls:")
print(f"  next(gen) = {next(gen)}")
print(f"  next(gen) = {next(gen)}")
print(f"  next(gen) = {next(gen)}")
# next(gen)  # Would raise StopIteration!

# --- Example 4.2: Using with a for loop ---
print("\n--- Generator with for loop ---")


def even_numbers(limit):
    """Produces even numbers up to the given limit."""
    num = 0
    while num <= limit:
        yield num
        num += 2


print("Even numbers (up to 20):")
for n in even_numbers(20):
    print(f"  {n}", end="")
print()  # Newline


# --- Example 4.3: Regular function vs Generator - Memory ---
print("\n--- Memory Comparison ---")


def create_list(n):
    """Puts the square of ALL numbers into a list."""
    result = []
    for i in range(n):
        result.append(i ** 2)
    return result


def create_generator(n):
    """Yields the square of numbers one at a time."""
    for i in range(n):
        yield i ** 2


n = 100000
the_list = create_list(n)
gen = create_generator(n)

print(f"List size      ({n} elements): "
      f"{sys.getsizeof(the_list):>10,} bytes")
print(f"Generator size ({n} elements): "
      f"{sys.getsizeof(gen):>10,} bytes")


# --- Example 4.4: Infinite sequence ---
print("\n--- Infinite Sequence ---")


def natural_numbers():
    """An infinite sequence of natural numbers."""
    n = 1
    while True:
        yield n
        n += 1


# Get the first 10 natural numbers
infinite_gen = natural_numbers()
first_10 = [next(infinite_gen) for _ in range(10)]
print(f"First 10 natural numbers: {first_10}")
# The generator is still running!
next_5 = [next(infinite_gen) for _ in range(5)]
print(f"Next 5: {next_5}")


# --- Example 4.5: Fibonacci Generator ---
print("\n--- Fibonacci Generator ---")


def fibonacci_gen():
    """An infinite Fibonacci sequence generator."""
    a, b = 0, 1
    while True:
        yield a
        a, b = b, a + b


fib = fibonacci_gen()
first_15_fib = [next(fib) for _ in range(15)]
print(f"First 15 Fibonacci: {first_15_fib}")


# --- Example 4.6: Reading a large file (concept) ---
print("\n--- Reading a Large File (Concept) ---")


def simulate_read_lines(total_lines=5):
    """Simulates reading lines from a file."""
    for i in range(1, total_lines + 1):
        yield f"Line {i}: This is line {i} of the file."


print("Reading lines from the file one by one:")
for line in simulate_read_lines():
    print(f"  {line}")

# Real-world usage:
# def read_large_file(file_path):
#     with open(file_path, 'r') as f:
#         for line in f:  # f already behaves like a generator
#             yield line.strip()


# --- Example 4.7: yield from ---
print("\n--- yield from ---")


def inner_generator():
    """A sub-generator."""
    yield "a"
    yield "b"
    yield "c"


# Without yield from:
def outer_generator_old():
    for value in inner_generator():
        yield value
    yield "d"
    yield "e"


# With yield from (cleaner):
def outer_generator_new():
    yield from inner_generator()
    yield "d"
    yield "e"


old_way = list(outer_generator_old())
new_way = list(outer_generator_new())
print(f"Without yield from: {old_way}")
print(f"With yield from:    {new_way}")


# --- Example 4.8: yield from with nested structures ---
def flatten(nested_list):
    """Flattens a nested list (recursive generator)."""
    for element in nested_list:
        if isinstance(element, list):
            yield from flatten(element)
        else:
            yield element


nested = [1, [2, 3], [4, [5, 6]], 7, [8, [9, [10]]]]
flat = list(flatten(nested))
print(f"\nNested: {nested}")
print(f"Flat:   {flat}")


# --- Example 4.9: Generator Pipeline ---
print("\n--- Generator Pipeline ---")


def generate_numbers(n):
    """Generates numbers from 1 to n."""
    for i in range(1, n + 1):
        yield i


def filter_even(numbers):
    """Passes only even numbers through."""
    for num in numbers:
        if num % 2 == 0:
            yield num


def square_them(numbers):
    """Squares the numbers."""
    for num in numbers:
        yield num ** 2


def take_first_n(numbers, n):
    """Takes the first n elements."""
    count = 0
    for num in numbers:
        if count >= n:
            return
        yield num
        count += 1


# Pipeline: numbers -> even filter -> square -> first 5
pipeline = take_first_n(
    square_them(
        filter_even(
            generate_numbers(100)
        )
    ),
    5
)

print("Pipeline result (squares of first 5 even numbers):")
print(f"  {list(pipeline)}")
# Important: All 100 numbers are NOT in memory! Each step
# only produces as many elements as needed.


# ============================================================================
# SECTION 5: CLOSURES
# ============================================================================
#
# What is a Closure?
#   An inner function "remembers" the variables of the enclosing outer
#   function -- even after the outer function has finished executing.
#
# Real-World Analogy:
#   Think of a factory:
#   - Outer function = The factory (sets up the production line)
#   - Inner function = The machine it produces (keeps working even
#     after the factory shuts down)
#   - Outer variables = Machine settings (remembered even after
#     the factory closes)
#
#   For example, a "chocolate factory" built a machine: "cocoa ratio 70%"
#   The factory closed, but the machine still makes chocolate at 70% cocoa.
# ============================================================================

print("\n" + "=" * 70)
print("SECTION 5: CLOSURES")
print("=" * 70)

# --- Example 5.1: Basic closure ---
print("\n--- Basic Closure ---")


def greeting_factory(greeting):
    """A factory that produces different greeting styles."""
    def greet(name):
        return f"{greeting}, {name}!"
    return greet


casual_greet = greeting_factory("Hey")
formal_greet = greeting_factory("Dear")
friendly_greet = greeting_factory("Hello")

print(f"casual_greet('Ali') = {casual_greet('Ali')}")
print(f"formal_greet('Ali') = {formal_greet('Ali')}")
print(f"friendly_greet('Ali') = {friendly_greet('Ali')}")

# greeting_factory has long finished but the inner function
# still remembers the 'greeting' variable!


# --- Example 5.2: Counter closure ---
print("\n--- Counter Closure ---")


def create_counter():
    """Creates a counter that increments by 1 each time it is called."""
    value = [0]  # Using a list because it is mutable

    def increment():
        value[0] += 1
        return value[0]

    def reset():
        value[0] = 0

    def get():
        return value[0]

    return increment, reset, get


increment, reset, get = create_counter()
print(f"increment() = {increment()}")
print(f"increment() = {increment()}")
print(f"increment() = {increment()}")
print(f"get() = {get()}")
reset()
print(f"After reset(): {get()}")
print(f"increment() = {increment()}")


# --- Example 5.3: The nonlocal keyword ---
print("\n--- The nonlocal Keyword ---")


def counter_nonlocal():
    """Creates a counter using nonlocal."""
    value = 0

    def increment():
        nonlocal value  # REQUIRED to modify the outer variable
        value += 1
        return value

    return increment


count = counter_nonlocal()
print(f"count() = {count()}")
print(f"count() = {count()}")
print(f"count() = {count()}")
# Without nonlocal, "value += 1" would raise an error
# because Python sees it as a local variable that has not been assigned yet


# --- Example 5.4: Function factory (Practical usage) ---
print("\n--- Function Factory ---")


def tax_calculator(rate):
    """Produces a function that calculates tax at a specific rate."""
    def calculate(amount):
        tax = amount * rate / 100
        return {
            "amount": amount,
            "tax_rate": f"{rate}%",
            "tax": tax,
            "total": amount + tax
        }
    return calculate


vat_calc = tax_calculator(20)
luxury_calc = tax_calculator(80)

print("VAT Calculation ($1000):")
vat_result = vat_calc(1000)
for k, v in vat_result.items():
    print(f"  {k}: {v}")

print("\nLuxury Tax Calculation ($1000):")
luxury_result = luxury_calc(1000)
for k, v in luxury_result.items():
    print(f"  {k}: {v}")


# --- Example 5.5: Memoization (manual caching) ---
print("\n--- Memoization (Manual Caching) ---")


def memoize(func):
    """A closure/decorator that caches results."""
    cache = {}

    @functools.wraps(func)
    def wrapper(*args):
        if args not in cache:
            cache[args] = func(*args)
            print(f"  Computed: {func.__name__}{args}")
        else:
            print(f"  From cache: {func.__name__}{args}")
        return cache[args]

    return wrapper


@memoize
def factorial(n):
    """Computes N factorial."""
    if n <= 1:
        return 1
    return n * factorial(n - 1)


print("Computing factorial(5):")
print(f"  Result: {factorial(5)}")
print("\nfactorial(3) again:")
print(f"  Result: {factorial(3)}")
print("\nComputing factorial(7) (up to 5 is cached):")
print(f"  Result: {factorial(7)}")


# --- Example 5.6: Special case - closure and loop trap ---
print("\n--- Closure and Loop Trap ---")

# WRONG: All functions see the same value!
functions_wrong = []
for i in range(5):
    functions_wrong.append(lambda: i)

print("WRONG (all same value):")
print(f"  {[f() for f in functions_wrong]}")  # [4,4,4,4,4]

# CORRECT: Capture the value with a default argument
functions_correct = []
for i in range(5):
    functions_correct.append(lambda x=i: x)

print("CORRECT (each one different):")
print(f"  {[f() for f in functions_correct]}")  # [0,1,2,3,4]

# Why? lambda: i -> sees the LAST value of i (all see 4)
#       lambda x=i: x -> at each loop iteration, the CURRENT
#       value of i is copied as a default argument


# ============================================================================
# EXERCISES
# ============================================================================

print("\n" + "=" * 70)
print("EXERCISES")
print("=" * 70)

# Exercise 1: Use sorted() with a lambda to sort the following list
# by absolute value (smallest to largest).
# List: [5, -3, 8, -1, 7, -9, 2, -6]
# Expected: [-1, 2, -3, 5, -6, 7, 8, -9]

exercise_list = [5, -3, 8, -1, 7, -9, 2, -6]
answer_1 = sorted(exercise_list, key=lambda x: abs(x))
print(f"\nExercise 1: {answer_1}")

# Exercise 2: Write a function that accepts any number of arguments
# and returns the difference between the largest and smallest.
# (Use *args)
# Example: spread(3, 7, 1, 9, 4) -> 8


def spread(*args):
    if not args:
        return 0
    return max(args) - min(args)


print(f"Exercise 2: spread(3,7,1,9,4) = {spread(3, 7, 1, 9, 4)}")

# Exercise 3: Write a decorator that counts how many times
# a function has been called.


def call_counter(func):
    """Counts how many times the function has been called."""
    @functools.wraps(func)
    def wrapper(*args, **kwargs):
        wrapper.call_count += 1
        return func(*args, **kwargs)
    wrapper.call_count = 0
    return wrapper


@call_counter
def hello():
    return "Hello!"


hello()
hello()
hello()
print(f"Exercise 3: hello was called {hello.call_count} times")

# Exercise 4: Write a generator that yields prime numbers
# up to a given limit.


def prime_numbers(limit):
    """Yields prime numbers up to the given limit."""
    for num in range(2, limit + 1):
        is_prime = True
        for divisor in range(2, int(num ** 0.5) + 1):
            if num % divisor == 0:
                is_prime = False
                break
        if is_prime:
            yield num


print(f"Exercise 4: {list(prime_numbers(50))}")

# Exercise 5: Write a "power_factory" closure.
# power_factory(n) -> returns a function that raises a number to the nth power
# Example: square = power_factory(2); square(5) -> 25
#          cube = power_factory(3); cube(5) -> 125


def power_factory(n):
    """Produces a function that computes the Nth power."""
    def power(x):
        return x ** n
    return power


square = power_factory(2)
cube = power_factory(3)
fourth = power_factory(4)
print(f"Exercise 5: square(5)={square(5)}, "
      f"cube(5)={cube(5)}, fourth(5)={fourth(5)}")

print("\n" + "=" * 70)
print("END OF LESSON 14 - You have learned advanced functions!")
print("=" * 70)
