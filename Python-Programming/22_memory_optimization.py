"""
21_memory_optimization.py - Memory Management and Optimization in Python
========================================================================

This lesson covers how Python manages memory behind the scenes,
how to measure and optimize memory usage, and common pitfalls
that lead to memory problems. Understanding memory management
makes you a better Python programmer — you'll write code that
is faster, uses less RAM, and avoids subtle bugs.

Topics covered:
    1. How Python Manages Memory
    2. Garbage Collection
    3. Memory Measurement
    4. Optimization Techniques
    5. Profiling Memory Usage
    6. Performance Tips
    7. Common Memory Pitfalls

Author: Python Learning Series
"""

# ============================================================================
# IMPORTS
# ============================================================================

import gc
import random
import sys
import array
import copy
import timeit
import tracemalloc
import weakref
from collections import Counter, deque
from contextlib import contextmanager

print("=" * 70)
print("   PYTHON MEMORY MANAGEMENT AND OPTIMIZATION")
print("=" * 70)


# ============================================================================
# SECTION 1: HOW PYTHON MANAGES MEMORY
# ============================================================================

print("\n" + "=" * 70)
print("SECTION 1: HOW PYTHON MANAGES MEMORY")
print("=" * 70)

# ---------------------------------------------------------------------------
# Real-World Analogy: Memory = Your Desk
# ---------------------------------------------------------------------------
#
# Imagine your computer's memory (RAM) is a DESK.
#
#   - Objects (numbers, strings, lists) = PAPERS on the desk
#   - Variables = STICKY LABELS you attach to papers
#   - Creating an object = Putting a new paper on the desk
#   - Assigning a variable = Sticking a label on a paper
#   - Garbage Collector = A CLEANING CREW that removes papers
#     nobody is looking at anymore
#
# Key insight: The label (variable) is NOT the paper (object).
# Multiple labels can point to the SAME paper!
# ---------------------------------------------------------------------------

# --- Everything is an Object ---
# In Python, literally everything is an object — even integers!
# Each object lives somewhere in memory and has:
#   1. A type (int, str, list, etc.)
#   2. A value (42, "hello", [1,2,3])
#   3. A reference count (how many variables point to it)

print("\n--- Everything is an Object ---")
x = 42
print(f"x = {x}")
print(f"Type of x: {type(x)}")          # <class 'int'>
print(f"Memory address of x: {id(x)}")  # unique integer address

# Even functions and classes are objects!
print(f"Type of print: {type(print)}")   # <class 'builtin_function_or_method'>
print(f"Type of int: {type(int)}")       # <class 'type'>


# --- Variables are LABELS, not BOXES ---
# This is one of the most important concepts in Python.
# A variable does NOT "contain" a value. It POINTS to an object.

print("\n--- Variables are Labels, Not Boxes ---")

a = [1, 2, 3]
b = a  # b now points to the SAME list object as a

print(f"a = {a}")
print(f"b = {b}")
print(f"id(a) = {id(a)}")
print(f"id(b) = {id(b)}")
print(f"a is b: {a is b}")  # True — same object!

# Modifying through b also changes a (same object!)
b.append(4)
print(f"After b.append(4): a = {a}")  # [1, 2, 3, 4]

# Now let's reassign b to a NEW list
b = [10, 20, 30]
print(f"After b = [10,20,30]: a = {a}, b = {b}")
print(f"a is b: {a is b}")  # False — different objects now


# --- Reference Counting ---
# Python keeps track of how many variables point to each object.
# sys.getrefcount() shows this count.
# NOTE: getrefcount() itself adds 1 temporary reference!

print("\n--- Reference Counting with sys.getrefcount() ---")

my_list = [1, 2, 3]
print(f"Refcount of my_list: {sys.getrefcount(my_list)}")
# Usually 2: one for my_list, one for the getrefcount() argument

another_ref = my_list
print(f"After another_ref = my_list: {sys.getrefcount(my_list)}")
# Now 3: my_list + another_ref + getrefcount argument

del another_ref
print(f"After del another_ref: {sys.getrefcount(my_list)}")
# Back to 2


# --- id() to Inspect Memory Addresses ---
print("\n--- Using id() to See Memory Addresses ---")

x = 256
y = 256
print("x = 256, y = 256")
print(f"id(x) = {id(x)}, id(y) = {id(y)}")
print(f"x is y: {x is y}")  # True! Python caches small integers

x = 257
y = 257
print("\nx = 257, y = 257")
print(f"id(x) = {id(x)}, id(y) = {id(y)}")
# May or may not be the same — depends on context
# In a script, Python may optimize this. In REPL, they differ.

# String interning example
s1 = "hello"
s2 = "hello"
print("\ns1 = 'hello', s2 = 'hello'")
print(f"s1 is s2: {s1 is s2}")  # True — Python interns small strings


# ============================================================================
# SECTION 2: GARBAGE COLLECTION
# ============================================================================

print("\n" + "=" * 70)
print("SECTION 2: GARBAGE COLLECTION")
print("=" * 70)

# ---------------------------------------------------------------------------
# Analogy: Garbage Collection = Cleaning Crew
#
# Imagine your desk (memory) is getting full of papers (objects).
# The cleaning crew (garbage collector) comes by and checks:
#   "Does anyone still need this paper?"
#   If NO labels point to it → throw it away (free memory).
#   If YES → leave it alone.
# ---------------------------------------------------------------------------

# --- Primary Mechanism: Reference Counting ---
# When refcount drops to 0, Python immediately frees the memory.

print("\n--- Reference Counting (Primary GC Mechanism) ---")


class TrackedObject:
    """An object that announces its creation and destruction."""
    def __init__(self, name):
        self.name = name
        print(f"  CREATED: {self.name}")

    def __del__(self):
        print(f"  DESTROYED: {self.name}")


print("Creating object...")
obj = TrackedObject("MyObject")

print("Deleting reference...")
del obj  # refcount -> 0, object is destroyed immediately
print("Object should be destroyed by now.\n")


# --- Circular References ---
# When A points to B and B points to A, neither refcount reaches 0.
# This is where the cyclic garbage collector comes in.

print("--- Circular References ---")


class Node:
    """A node that can point to another node."""
    def __init__(self, name):
        self.name = name
        self.partner = None

    def __repr__(self):
        partner_name = self.partner.name if self.partner else "None"
        return f"Node({self.name}, partner={partner_name})"


node_a = Node("A")
node_b = Node("B")
node_a.partner = node_b  # A -> B
node_b.partner = node_a  # B -> A (circular!)

print(f"node_a: {node_a}")
print(f"node_b: {node_b}")
print("These form a circular reference: A -> B -> A -> B -> ...")
print("Reference counting alone cannot clean these up!\n")

# Clean up for the demo
del node_a, node_b


# --- The gc Module ---
print("--- The gc Module ---")

# gc.get_count() shows objects in each generation
print(f"GC counts (gen0, gen1, gen2): {gc.get_count()}")

# gc.collect() forces garbage collection
collected = gc.collect()
print(f"gc.collect() freed {collected} objects")

# gc.get_count() after collection
print(f"GC counts after collect: {gc.get_count()}")


# --- Generational Garbage Collection ---
# Python uses 3 generations:
#   Generation 0: New objects. Collected most frequently.
#   Generation 1: Survived one collection. Collected less often.
#   Generation 2: Long-lived objects. Collected rarely.
#
# Idea: Most objects die young (temporary variables, etc.)
# So checking young objects more often is efficient.

print("\n--- Generational GC ---")
thresholds = gc.get_threshold()
print(f"GC thresholds: {thresholds}")
print(f"  Gen 0 collected every {thresholds[0]} allocations")
print(f"  Gen 1 collected every {thresholds[1]} Gen 0 collections")
print(f"  Gen 2 collected every {thresholds[2]} Gen 1 collections")


# --- weakref Module ---
# A weak reference lets you refer to an object WITHOUT preventing
# the garbage collector from cleaning it up.
# Useful for caches — you want to cache something, but not forever.

print("\n--- weakref Module (Brief) ---")


class BigData:
    """Simulates a large object we might want to cache."""
    def __init__(self, name):
        self.name = name
        self.data = list(range(100))

    def __repr__(self):
        return f"BigData({self.name})"


data = BigData("important_dataset")
weak = weakref.ref(data)

print(f"Object: {data}")
print(f"Weak ref alive: {weak() is not None}")  # True
print(f"Weak ref value: {weak()}")               # BigData(...)

del data
# Now the object may be garbage collected
print(f"After del: weak ref alive: {weak() is not None}")  # False


# ============================================================================
# SECTION 3: MEMORY MEASUREMENT
# ============================================================================

print("\n" + "=" * 70)
print("SECTION 3: MEMORY MEASUREMENT")
print("=" * 70)

# ---------------------------------------------------------------------------
# Analogy: Measuring Memory = Weighing Objects on a Scale
#
# sys.getsizeof() is like weighing a box — it tells you the weight
# of the box itself, but NOT the weight of things inside the box.
# A list's "size" includes the list structure, but NOT the elements.
# ---------------------------------------------------------------------------

# --- sys.getsizeof() ---
print("\n--- sys.getsizeof() — Single Object Size ---")

print(f"int(0):        {sys.getsizeof(0)} bytes")
print(f"int(1):        {sys.getsizeof(1)} bytes")
print(f"int(2**30):    {sys.getsizeof(2**30)} bytes")
print(f"float(3.14):   {sys.getsizeof(3.14)} bytes")
print(f"bool(True):    {sys.getsizeof(True)} bytes")
print(f"str(''):       {sys.getsizeof('')} bytes")
print(f"str('hello'):  {sys.getsizeof('hello')} bytes")
print(f"str('a'*100):  {sys.getsizeof('a' * 100)} bytes")
print(f"None:          {sys.getsizeof(None)} bytes")


# --- Why getsizeof Can Be Misleading ---
print("\n--- Why getsizeof() Can Be Misleading ---")

small_list = [1, 2, 3]
print(f"sys.getsizeof([1,2,3]): {sys.getsizeof(small_list)} bytes")
print("But this does NOT include the size of 1, 2, and 3 themselves!")
print(f"Size of each int: ~{sys.getsizeof(1)} bytes")

total = sys.getsizeof(small_list)
for item in small_list:
    total += sys.getsizeof(item)
print(f"True total (list + elements): {total} bytes")


# --- Comparing Data Structures ---
print("\n--- Memory: list vs tuple vs set vs dict ---")

n = 1000
data_list = list(range(n))
data_tuple = tuple(range(n))
data_set = set(range(n))
data_dict = {i: i for i in range(n)}

print(f"list  of {n} ints: {sys.getsizeof(data_list):>8} bytes")
print(f"tuple of {n} ints: {sys.getsizeof(data_tuple):>8} bytes")
print(f"set   of {n} ints: {sys.getsizeof(data_set):>8} bytes")
print(f"dict  of {n} ints: {sys.getsizeof(data_dict):>8} bytes")
print("\nTuples are smaller than lists (no extra space for growth).")
print("Sets and dicts use hash tables, so they use more memory.")


# --- list vs range vs generator ---
print("\n--- Memory: list vs range vs generator ---")

big_list = list(range(1_000_000))
big_range = range(1_000_000)


def big_generator():
    """A generator that yields numbers 0 to 999999."""
    for i in range(1_000_000):
        yield i


gen = big_generator()

print(f"list(range(1M)):  {sys.getsizeof(big_list):>10} bytes")
print(f"range(1M):        {sys.getsizeof(big_range):>10} bytes")
print(f"generator:        {sys.getsizeof(gen):>10} bytes")
print("\nrange and generators use almost NO memory!")
print("They generate values on-the-fly instead of storing them all.")

del big_list  # free memory


# --- __slots__ for Memory Savings ---
print("\n--- __slots__ for Memory Savings ---")


class RegularPoint:
    """A regular class — uses a __dict__ for attributes."""
    def __init__(self, x, y):
        self.x = x
        self.y = y


class SlottedPoint:
    """A class with __slots__ — no __dict__, fixed attributes."""
    __slots__ = ['x', 'y']

    def __init__(self, x, y):
        self.x = x
        self.y = y


regular = RegularPoint(1, 2)
slotted = SlottedPoint(1, 2)

print(f"RegularPoint instance: {sys.getsizeof(regular)} bytes")
print(f"  + __dict__:          {sys.getsizeof(regular.__dict__)} bytes")
total_regular = sys.getsizeof(regular) + sys.getsizeof(regular.__dict__)
print(f"  Total:               {total_regular} bytes")
print(f"SlottedPoint instance: {sys.getsizeof(slotted)} bytes")
print("\n__slots__ saves memory by eliminating the per-instance __dict__.")
print("This matters when you create millions of instances!")


# ============================================================================
# SECTION 4: OPTIMIZATION TECHNIQUES
# ============================================================================

print("\n" + "=" * 70)
print("SECTION 4: OPTIMIZATION TECHNIQUES")
print("=" * 70)

# ---------------------------------------------------------------------------
# Analogy: Optimization = Packing a Suitcase Efficiently
#
# You can throw everything into a huge suitcase (list), or you can:
#   - Use vacuum bags (generators — compress data on the fly)
#   - Roll clothes tightly (tuples — compact, immutable)
#   - Use packing cubes (specialized data structures)
# ---------------------------------------------------------------------------

# --- Generators Instead of Lists ---
print("\n--- Generators vs Lists (Memory Comparison) ---")


def squares_list(n):
    """Returns a list of squares — stores ALL values in memory."""
    result = []
    for i in range(n):
        result.append(i ** 2)
    return result


def squares_generator(n):
    """Yields squares one at a time — stores only ONE value."""
    for i in range(n):
        yield i ** 2


n = 100_000
sq_list = squares_list(n)
sq_gen = squares_generator(n)

print(f"List of {n} squares: {sys.getsizeof(sq_list):>10} bytes")
print(f"Generator of squares: {sys.getsizeof(sq_gen):>10} bytes")
print("Generator uses ~100x less memory!")

# Both produce the same results:
print(f"Sum from list:      {sum(sq_list)}")
print(f"Sum from generator: {sum(squares_generator(n))}")

del sq_list


# --- __slots__ Before/After Comparison ---
print("\n--- __slots__: Before/After with Many Instances ---")

N_INSTANCES = 10_000

regular_points = [RegularPoint(i, i) for i in range(N_INSTANCES)]
slotted_points = [SlottedPoint(i, i) for i in range(N_INSTANCES)]

# Approximate total memory
regular_mem = sum(
    sys.getsizeof(p) + sys.getsizeof(p.__dict__)
    for p in regular_points
)
slotted_mem = sum(sys.getsizeof(p) for p in slotted_points)

print(f"{N_INSTANCES} RegularPoint instances: ~{regular_mem:>10} bytes")
print(f"{N_INSTANCES} SlottedPoint instances: ~{slotted_mem:>10} bytes")
print(f"Memory saved: ~{regular_mem - slotted_mem:>10} bytes")
savings_pct = (1 - slotted_mem / regular_mem) * 100
print(f"Savings: ~{savings_pct:.1f}%")

del regular_points, slotted_points


# --- String Interning ---
print("\n--- String Interning (Python's Cache) ---")
# Python caches small integers (-5 to 256) and short strings.

a = 100
b = 100
print(f"a = 100, b = 100: a is b -> {a is b}")  # True (cached)

a = 1000
b = 1000
print(f"a = 1000, b = 1000: a is b -> {a is b}")  # May vary

s1 = "hello"
s2 = "hello"
print(f"'hello' is 'hello': {s1 is s2}")  # True (interned)

s1 = "hello world!"
s2 = "hello world!"
print(f"'hello world!' is 'hello world!': {s1 is s2}")  # May vary

# You can force interning with sys.intern()
s1 = sys.intern("a long string that we want cached")
s2 = sys.intern("a long string that we want cached")
print(f"After sys.intern(): s1 is s2 -> {s1 is s2}")  # True


# --- Tuples vs Lists for Immutable Data ---
print("\n--- Tuples vs Lists (Use Tuples for Immutable Data) ---")

coords_list = [3.14, 2.71, 1.41]
coords_tuple = (3.14, 2.71, 1.41)

print(f"List size:  {sys.getsizeof(coords_list)} bytes")
print(f"Tuple size: {sys.getsizeof(coords_tuple)} bytes")
print("Tuples are smaller because they don't need resize overhead.")
print("Use tuples when data won't change!")


# --- array.array for Numeric Data ---
print("\n--- array.array for Homogeneous Numeric Data ---")

# A regular list of integers stores Python int objects (28+ bytes each)
# array.array stores raw C-level values (4 or 8 bytes each)

int_list = list(range(10_000))
int_array = array.array('i', range(10_000))  # 'i' = signed int

print(f"list of 10K ints:  {sys.getsizeof(int_list):>10} bytes")
print(f"array of 10K ints: {sys.getsizeof(int_array):>10} bytes")
print("array.array is much more compact for numeric data!")


# --- deque vs list ---
print("\n--- collections.deque vs list ---")
# deque is optimized for adding/removing from both ends.
# list is only fast for appending/popping from the right end.

print("list.insert(0, x) is O(n) — must shift all elements")
print("deque.appendleft(x) is O(1) — no shifting needed")
demo_deque = deque([1, 2, 3])
demo_deque.appendleft(0)
print(f"deque demo: {demo_deque}")
print()

# Demonstrate timing difference
n = 50_000
list_time = timeit.timeit(
    'lst.insert(0, 1)',
    setup='lst = list(range(1000))',
    number=n
)
deque_time = timeit.timeit(
    'd.appendleft(1)',
    setup='from collections import deque; d = deque(range(1000))',
    number=n
)
print(f"list.insert(0, x)  x{n}: {list_time:.4f}s")
print(f"deque.appendleft(x) x{n}: {deque_time:.4f}s")
print(f"deque is {list_time / deque_time:.1f}x faster for left operations!")


# --- Set vs List for Lookups ---
print("\n--- Set Lookups vs List Lookups ---")
# Searching in a list is O(n) — checks each element one by one.
# Searching in a set is O(1) — uses a hash table.

n = 100_000
search_list = list(range(n))
search_set = set(range(n))

# Search for the last element (worst case for list)
target = n - 1

list_lookup = timeit.timeit(
    f'{target} in search_list',
    globals={'search_list': search_list},
    number=100
)
set_lookup = timeit.timeit(
    f'{target} in search_set',
    globals={'search_set': search_set},
    number=100
)
print(f"'{target} in list' (100 times): {list_lookup:.4f}s")
print(f"'{target} in set'  (100 times): {set_lookup:.6f}s")
print(f"Set lookup is {list_lookup / set_lookup:.0f}x faster!")
print("Always use sets for membership testing!")


# --- del Keyword ---
print("\n--- The del Keyword ---")
# del removes a reference. If it was the last reference, the object
# is freed immediately (via reference counting).

huge_data = list(range(1_000_000))
print(f"huge_data exists: {len(huge_data)} elements")
del huge_data
print("del huge_data -> memory freed (if no other references)")
# print(huge_data)  # This would raise NameError


# --- Context Managers for Resource Cleanup ---
print("\n--- Context Managers for Resource Cleanup ---")
# Context managers (with statement) ensure resources are cleaned up
# even if an exception occurs.

print("Bad:  f = open('file.txt')  # might forget to close!")
print("Good: with open('file.txt') as f:  # auto-closes!")
print()

# Example with a custom context manager:


@contextmanager
def managed_resource(name):
    """Simulates acquiring and releasing a resource."""
    print(f"  Acquiring {name}...")
    yield name
    print(f"  Releasing {name}...")


with managed_resource("database_connection") as resource:
    print(f"  Using {resource}")
print("  Resource is guaranteed to be released.\n")


# ============================================================================
# SECTION 5: PROFILING MEMORY USAGE
# ============================================================================

print("\n" + "=" * 70)
print("SECTION 5: PROFILING MEMORY USAGE")
print("=" * 70)

# ---------------------------------------------------------------------------
# Analogy: Profiling = Using a Pedometer for Your Program
#
# Just like a pedometer tracks your steps, tracemalloc tracks
# every memory allocation your program makes. It tells you
# WHERE memory is being used and HOW MUCH.
# ---------------------------------------------------------------------------

# --- tracemalloc Module ---
print("\n--- tracemalloc: Tracking Memory Allocations ---")

tracemalloc.start()

# Do some work that allocates memory
data1 = [i ** 2 for i in range(10_000)]
data2 = {str(i): i for i in range(5_000)}
data3 = list(range(50_000))

current, peak = tracemalloc.get_traced_memory()
print(f"Current memory usage: {current / 1024:.1f} KB")
print(f"Peak memory usage:    {peak / 1024:.1f} KB")


# --- Taking Snapshots ---
print("\n--- Memory Snapshots ---")

snapshot = tracemalloc.take_snapshot()
top_stats = snapshot.statistics('lineno')

print("Top 5 memory allocations:")
for idx, stat in enumerate(top_stats[:5], 1):
    print(f"  {idx}. {stat}")

tracemalloc.stop()
del data1, data2, data3


# --- Profiling a Function ---
print("\n--- Profiling a Function's Memory Usage ---")


def profile_memory(func, *args, **kwargs):
    """Run a function and report its memory usage."""
    tracemalloc.start()
    result = func(*args, **kwargs)
    current, peak = tracemalloc.get_traced_memory()
    tracemalloc.stop()
    print(f"  Function: {func.__name__}")
    print(f"  Current: {current / 1024:.1f} KB")
    print(f"  Peak:    {peak / 1024:.1f} KB")
    return result


def create_list(n):
    """Creates a list of n squares."""
    return [i ** 2 for i in range(n)]


def create_generator_sum(n):
    """Sums squares using a generator (memory efficient)."""
    return sum(i ** 2 for i in range(n))


print("List approach:")
profile_memory(create_list, 100_000)

print("\nGenerator approach:")
profile_memory(create_generator_sum, 100_000)
print("\nThe generator approach uses far less memory!")


# ============================================================================
# SECTION 6: PERFORMANCE TIPS
# ============================================================================

print("\n" + "=" * 70)
print("SECTION 6: PERFORMANCE TIPS")
print("=" * 70)

# ---------------------------------------------------------------------------
# Analogy: Performance = Racing a Car
#
# You can make a car faster by:
#   - Using a better engine (better algorithm)
#   - Removing weight (less memory usage)
#   - Taking shortcuts (caching, local variables)
# ---------------------------------------------------------------------------

# --- Local Variables are Faster than Global ---
print("\n--- Local vs Global Variables (LEGB Lookup) ---")
# Python looks up variables in this order: Local, Enclosing, Global, Built-in
# Local lookups are fastest because they use a fixed array (not a dict).

global_list = list(range(1000))


def sum_with_global():
    """Uses a global variable — slower lookup."""
    total = 0
    for x in global_list:
        total += x
    return total


def sum_with_local():
    """Uses a local variable — faster lookup."""
    local_list = list(range(1000))
    total = 0
    for x in local_list:
        total += x
    return total


t_global = timeit.timeit(sum_with_global, number=1000)
t_local = timeit.timeit(sum_with_local, number=1000)
print(f"Global variable: {t_global:.4f}s")
print(f"Local variable:  {t_local:.4f}s")
print("Local variables have slightly faster access (fixed array vs dict).")


# --- List Comprehension vs For Loop ---
print("\n--- List Comprehension vs For Loop ---")


def loop_approach(n):
    """Build a list using a for loop."""
    result = []
    for i in range(n):
        result.append(i ** 2)
    return result


def comprehension_approach(n):
    """Build a list using list comprehension."""
    return [i ** 2 for i in range(n)]


n = 50_000
t_loop = timeit.timeit(lambda: loop_approach(n), number=10)
t_comp = timeit.timeit(lambda: comprehension_approach(n), number=10)
print(f"For loop:           {t_loop:.4f}s")
print(f"List comprehension: {t_comp:.4f}s")
print(f"Comprehension is {t_loop / t_comp:.1f}x faster!")
print("Comprehensions are optimized at the C level in CPython.")


# --- String Joining: join() vs += ---
print("\n--- String Joining: ''.join() vs += ---")
# Strings are immutable. Using += creates a new string each time!
# ''.join() is O(n), while += is O(n^2).


def join_with_plus(n):
    """Build a string using += (slow for large n)."""
    result = ""
    for i in range(n):
        result += str(i)
    return result


def join_with_join(n):
    """Build a string using ''.join() (fast)."""
    return ''.join(str(i) for i in range(n))


n = 20_000
t_plus = timeit.timeit(lambda: join_with_plus(n), number=5)
t_join = timeit.timeit(lambda: join_with_join(n), number=5)
print(f"String +=:     {t_plus:.4f}s")
print(f"''.join():     {t_join:.4f}s")
print(f"join() is {t_plus / t_join:.1f}x faster!")
print("Always use ''.join() for building strings from parts.")


# --- map/filter vs Comprehensions ---
print("\n--- map/filter vs Comprehensions ---")

data = list(range(100_000))

t_map = timeit.timeit(
    lambda: list(map(lambda x: x ** 2, data)), number=10
)
t_comp = timeit.timeit(
    lambda: [x ** 2 for x in data], number=10
)
print(f"map() + lambda:     {t_map:.4f}s")
print(f"List comprehension: {t_comp:.4f}s")
print("Comprehensions are usually faster when a lambda is involved.")
print("map() with a built-in function (no lambda) can be faster:")

t_map2 = timeit.timeit(
    lambda: list(map(str, data)), number=10
)
t_comp2 = timeit.timeit(
    lambda: [str(x) for x in data], number=10
)
print(f"map(str, data):     {t_map2:.4f}s")
print(f"[str(x) for x...]: {t_comp2:.4f}s")


# --- timeit Module for Benchmarking ---
print("\n--- Using timeit for Benchmarking ---")

# Simple usage with a string
result = timeit.timeit('"hello" + " " + "world"', number=100_000)
print(f"String concatenation (100K times): {result:.4f}s")

# Using timeit.repeat for multiple runs
results = timeit.repeat(
    '[x**2 for x in range(100)]',
    number=1000,
    repeat=3
)
print(f"Comprehension (3 runs of 1000): {results}")
print(f"Best: {min(results):.4f}s")


# --- Practical: Benchmark Different Approaches ---
print("\n--- Benchmark: Finding Common Elements ---")

list1 = list(range(10_000))
list2 = list(range(5_000, 15_000))


def common_with_loop(a, b):
    """Find common elements using nested loops — O(n*m)."""
    result = []
    for item in a:
        if item in b:
            result.append(item)
    return result


def common_with_set(a, b):
    """Find common elements using set intersection — O(n+m)."""
    return list(set(a) & set(b))


def common_with_comp(a, b):
    """Find common elements using comprehension + set — O(n+m)."""
    set_b = set(b)
    return [item for item in a if item in set_b]


t1 = timeit.timeit(
    lambda: common_with_loop(list1[:500], list2[:500]),
    number=10
)
t2 = timeit.timeit(
    lambda: common_with_set(list1, list2),
    number=10
)
t3 = timeit.timeit(
    lambda: common_with_comp(list1, list2),
    number=10
)
print(f"Nested loop (500 elements): {t1:.4f}s")
print(f"Set intersection (10K):     {t2:.4f}s")
print(f"Comprehension + set (10K):  {t3:.4f}s")
print("Sets make a HUGE difference for membership testing!")


# ============================================================================
# SECTION 7: COMMON MEMORY PITFALLS
# ============================================================================

print("\n" + "=" * 70)
print("SECTION 7: COMMON MEMORY PITFALLS")
print("=" * 70)

# ---------------------------------------------------------------------------
# Analogy: Pitfalls = Potholes on a Road
#
# These are common traps that even experienced Python developers
# fall into. Knowing them saves hours of debugging.
# ---------------------------------------------------------------------------

# --- Pitfall 1: Mutable Default Arguments ---
print("\n--- Pitfall 1: Mutable Default Arguments ---")
print("THE most famous Python gotcha!\n")


def bad_append(item, items=[]):
    """BAD: Default list is shared across ALL calls!"""
    items.append(item)
    return items


print(f"bad_append(1): {bad_append(1)}")  # [1]
print(f"bad_append(2): {bad_append(2)}")  # [1, 2] — NOT [2]!
print(f"bad_append(3): {bad_append(3)}")  # [1, 2, 3] — NOT [3]!
print("The default list is created ONCE and reused!\n")


def good_append(item, items=None):
    """GOOD: Use None and create a new list each time."""
    if items is None:
        items = []
    items.append(item)
    return items


print(f"good_append(1): {good_append(1)}")  # [1]
print(f"good_append(2): {good_append(2)}")  # [2]
print(f"good_append(3): {good_append(3)}")  # [3]
print("Each call gets its own fresh list!")


# --- Pitfall 2: Large Lists When Generators Suffice ---
print("\n--- Pitfall 2: Large Lists vs Generators ---")


def process_large_data_bad(n):
    """BAD: Creates a huge list in memory."""
    data = [i ** 2 for i in range(n)]  # Entire list in memory
    return sum(data)


def process_large_data_good(n):
    """GOOD: Uses a generator — constant memory."""
    return sum(i ** 2 for i in range(n))  # One value at a time


# Both give the same result, but memory usage is vastly different
print(f"Bad (list):      {process_large_data_bad(100_000)}")
print(f"Good (generator): {process_large_data_good(100_000)}")
print("Same result, but generator uses almost no extra memory!")


# --- Pitfall 3: Not Closing Files/Connections ---
print("\n--- Pitfall 3: Resource Leaks ---")
print("BAD:")
print("  f = open('data.txt')")
print("  data = f.read()")
print("  # Forgot f.close() — file handle leaked!")
print()
print("GOOD:")
print("  with open('data.txt') as f:")
print("      data = f.read()")
print("  # File is automatically closed, even if exception occurs!")


# --- Pitfall 4: Circular References ---
print("\n--- Pitfall 4: Circular References ---")


class Parent:
    """Demonstrates circular reference."""
    def __init__(self, name):
        self.name = name
        self.children = []

    def add_child(self, child):
        self.children.append(child)
        child.parent = self  # Creates circular ref


class Child:
    """Demonstrates circular reference."""
    def __init__(self, name):
        self.name = name
        self.parent = None


parent = Parent("Alice")
child = Child("Bob")
parent.add_child(child)
print(f"parent.children: {[c.name for c in parent.children]}")
print(f"child.parent: {child.parent.name}")
print("Circular: parent -> child -> parent -> child -> ...")
print("Fix: Use weakref for the back-reference:")
print("  child.parent = weakref.ref(self)")

del parent, child


# --- Pitfall 5: Unnecessary Copies ---
print("\n--- Pitfall 5: Copying Large Data Structures ---")

original = [[1, 2, 3], [4, 5, 6], [7, 8, 9]]

# Shallow copy — copies the outer list, but inner lists are shared
shallow = copy.copy(original)
shallow[0][0] = 999
print(f"After shallow copy + modify: original = {original}")
print("Shallow copy shares inner objects!")

# Reset
original[0][0] = 1

# Deep copy — copies everything recursively
deep = copy.deepcopy(original)
deep[0][0] = 999
print(f"After deep copy + modify: original = {original}")
print("Deep copy is independent but uses more memory and time.")
print()
print("Rule: Only deepcopy when you actually need independence.")
print("For read-only data, share the reference!")


# ============================================================================
# EXERCISES
# ============================================================================

print("\n" + "=" * 70)
print("EXERCISES")
print("=" * 70)

print("""
Exercise 1: Memory Detective
-----------------------------
Given the following code, predict the output:

    a = [1, 2, 3]
    b = a
    c = a[:]
    b.append(4)
    c.append(5)
    print(a)  # What is printed?
    print(a is b)  # True or False?
    print(a is c)  # True or False?

Write your answer, then run it to check!


Exercise 2: Slots Savings Calculator
--------------------------------------
Create two classes: RegularStudent (without __slots__) and
SlottedStudent (with __slots__). Both should have attributes:
name, age, grade, school.

Create 100,000 instances of each and measure the total memory
difference using sys.getsizeof().


Exercise 3: Generator vs List Memory
--------------------------------------
Write a function that reads numbers and returns their squares.
Write two versions:
  a) One that returns a list of all squares
  b) One that uses yield (generator)

Use tracemalloc to measure the peak memory usage of each
when processing 1,000,000 numbers.


Exercise 4: Benchmark Challenge
---------------------------------
You need to count how many times each word appears in a large
text. Implement three approaches:
  a) Using a regular dict with if/else
  b) Using dict.get()
  c) Using collections.Counter

Use timeit to benchmark all three with a text of 100,000 words.
Which is fastest?


Exercise 5: Memory Leak Detector
----------------------------------
The following class has a memory leak due to circular references.
Fix it using weakref:

    class EventEmitter:
        def __init__(self):
            self.listeners = []

        def add_listener(self, listener):
            self.listeners.append(listener)
            listener.emitter = self  # circular!

    class EventListener:
        def __init__(self, name):
            self.name = name
            self.emitter = None

Fix the circular reference using weakref.ref() for the
back-reference from EventListener to EventEmitter.
""")


# ============================================================================
# EXERCISE SOLUTIONS
# ============================================================================

print("=" * 70)
print("EXERCISE SOLUTIONS")
print("=" * 70)

# --- Exercise 1 Solution ---
print("\n--- Exercise 1 Solution ---")
a = [1, 2, 3]
b = a          # b points to same list
c = a[:]       # c is a COPY (new list)
b.append(4)    # modifies the original (a and b are the same)
c.append(5)    # modifies only c
print(f"a = {a}")            # [1, 2, 3, 4]
print(f"a is b: {a is b}")   # True
print(f"a is c: {a is c}")   # False


# --- Exercise 2 Solution ---
print("\n--- Exercise 2 Solution ---")


class RegularStudent:
    def __init__(self, name, age, grade, school):
        self.name = name
        self.age = age
        self.grade = grade
        self.school = school


class SlottedStudent:
    __slots__ = ['name', 'age', 'grade', 'school']

    def __init__(self, name, age, grade, school):
        self.name = name
        self.age = age
        self.grade = grade
        self.school = school


n_students = 100_000
regulars = [
    RegularStudent("Alice", 20, "A", "MIT")
    for _ in range(n_students)
]
slotteds = [
    SlottedStudent("Alice", 20, "A", "MIT")
    for _ in range(n_students)
]

reg_mem = sum(
    sys.getsizeof(s) + sys.getsizeof(s.__dict__)
    for s in regulars
)
slot_mem = sum(sys.getsizeof(s) for s in slotteds)
print(f"Regular: {reg_mem:>12} bytes")
print(f"Slotted: {slot_mem:>12} bytes")
print(f"Saved:   {reg_mem - slot_mem:>12} bytes")
print(f"Savings: {(1 - slot_mem / reg_mem) * 100:.1f}%")

del regulars, slotteds


# --- Exercise 3 Solution ---
print("\n--- Exercise 3 Solution ---")


def squares_list_version(n):
    return [i ** 2 for i in range(n)]


def squares_gen_version(n):
    for i in range(n):
        yield i ** 2


n = 1_000_000

tracemalloc.start()
result = sum(squares_list_version(n))
_, peak_list = tracemalloc.get_traced_memory()
tracemalloc.stop()

tracemalloc.start()
result = sum(squares_gen_version(n))
_, peak_gen = tracemalloc.get_traced_memory()
tracemalloc.stop()

print(f"List peak memory:      {peak_list / 1024:.1f} KB")
print(f"Generator peak memory: {peak_gen / 1024:.1f} KB")
print(f"Generator uses {peak_list / max(peak_gen, 1):.0f}x less memory!")


# --- Exercise 4 Solution ---
print("\n--- Exercise 4 Solution ---")

words = ["apple", "banana", "cherry", "date", "elderberry"]
text = [random.choice(words) for _ in range(100_000)]


def count_if_else(text_data):
    counts = {}
    for word in text_data:
        if word in counts:
            counts[word] += 1
        else:
            counts[word] = 1
    return counts


def count_get(text_data):
    counts = {}
    for word in text_data:
        counts[word] = counts.get(word, 0) + 1
    return counts


def count_counter(text_data):
    return Counter(text_data)


t1 = timeit.timeit(lambda: count_if_else(text), number=50)
t2 = timeit.timeit(lambda: count_get(text), number=50)
t3 = timeit.timeit(lambda: count_counter(text), number=50)

print(f"if/else:  {t1:.4f}s")
print(f"dict.get: {t2:.4f}s")
print(f"Counter:  {t3:.4f}s")
print(f"Winner: {'Counter' if t3 < t1 and t3 < t2 else 'dict'}")


# --- Exercise 5 Solution ---
print("\n--- Exercise 5 Solution ---")


class EventEmitter:
    def __init__(self):
        self.listeners = []

    def add_listener(self, listener):
        self.listeners.append(listener)
        # Use weakref to avoid circular reference
        listener.emitter = weakref.ref(self)


class EventListener:
    def __init__(self, name):
        self.name = name
        self.emitter = None

    def get_emitter(self):
        """Access the emitter through the weak reference."""
        if self.emitter is not None:
            return self.emitter()  # Call the weakref to get object
        return None


emitter = EventEmitter()
listener1 = EventListener("listener_1")
listener2 = EventListener("listener_2")

emitter.add_listener(listener1)
emitter.add_listener(listener2)

print(f"Listener 1 emitter: {listener1.get_emitter()}")
print(f"Listener 2 emitter: {listener2.get_emitter()}")
print("No circular reference! Garbage collector can clean up properly.")

print("\n" + "=" * 70)
print("END OF LESSON 21: MEMORY MANAGEMENT AND OPTIMIZATION")
print("=" * 70)
