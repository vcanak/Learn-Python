"""
=============================================================================
                      LISTS & TUPLES IN PYTHON
=============================================================================
Lists and tuples are ordered sequences — they keep items in the order
you put them in, and you access items by their position (index).

| Type  | Mutable? | Ordered? | Duplicates? | Syntax       |
|-------|----------|----------|-------------|--------------|
| list  | Yes      | Yes      | Yes         | [1, 2, 3]    |
| tuple | No       | Yes      | Yes         | (1, 2, 3)    |

REAL-WORLD ANALOGIES:
- A LIST is like a numbered shelf: items have positions, you can
  rearrange, add, or remove items freely.
- A TUPLE is like a sealed envelope: once you put data in, it can't
  change. Use when data should stay constant (coordinates, RGB colors).

MUTABLE vs IMMUTABLE:
- Mutable (list)    = can be changed after creation
- Immutable (tuple) = CANNOT be changed after creation
=============================================================================
"""

import copy
import math
from collections import Counter, namedtuple


# ════════════════════════════════════════════════════════════════════════════
#                              1. LISTS
# ════════════════════════════════════════════════════════════════════════════
# A list is an ordered, mutable collection. You can add, remove, and change
# elements after creation.
#
# REAL-WORLD ANALOGY:
# A list is like a shopping list: you can add items, cross them off,
# rearrange them, and the order matters (you might want to buy milk
# BEFORE eggs).

print("=" * 60)
print("                        LISTS")
print("=" * 60)

# --- 1.1 Creating lists ---
# There are several ways to create a list:
empty_list = []                          # Method 1: empty brackets
empty_list_v2 = list()                   # Method 2: list() constructor
numbers = [10, 20, 30, 40, 50]
mixed = [1, "hello", 3.14, True]         # lists can hold different types
nested = [[1, 2], [3, 4], [5, 6]]        # list of lists

print(f"numbers: {numbers}")
print(f"mixed:   {mixed}")
print(f"nested:  {nested}")

# Creating lists from other types:
chars_from_string = list("Python")       # ['P', 'y', 't', 'h', 'o', 'n']
nums_from_range = list(range(5))         # [0, 1, 2, 3, 4]
print(f"From string: {chars_from_string}")
print(f"From range:  {nums_from_range}")


# --- 1.2 Indexing and slicing ---
# Indexing: access a single element (0-based)
#
# BEGINNER TIP: Python uses ZERO-BASED indexing. The first element is
# at index 0, not 1. This trips up almost every beginner!
#
#  Index:     0    1    2    3    4
#  List:    [10,  20,  30,  40,  50]
#  Neg idx:  -5   -4   -3   -2   -1
#
# Negative index: -1 is the last element, -2 is second to last, etc.
print(f"\nnumbers[0]  = {numbers[0]}")    # 10
print(f"numbers[-1] = {numbers[-1]}")     # 50

# COMMON MISTAKE: IndexError
# If you try numbers[10] on a 5-element list, Python raises an IndexError.
# Always check len(your_list) if unsure.

# Slicing: list[start:stop:step]  (stop is exclusive)
# Think of slicing as: "start AT this index, stop BEFORE this index"
print(f"numbers[1:4]   = {numbers[1:4]}")    # [20, 30, 40]
print(f"numbers[:3]    = {numbers[:3]}")     # [10, 20, 30]
print(f"numbers[::2]   = {numbers[::2]}")    # [10, 30, 50] every 2nd
print(f"numbers[::-1]  = {numbers[::-1]}")   # [50, 40, 30, 20, 10] reversed

# More slicing examples:
print(f"numbers[2:]    = {numbers[2:]}")     # [30, 40, 50] from index 2 on
print(f"numbers[-3:]   = {numbers[-3:]}")    # [30, 40, 50] last 3 items
print(f"numbers[:-2]   = {numbers[:-2]}")    # [10, 20, 30] all except last 2

# IMPORTANT: Slicing NEVER raises an IndexError, even with out-of-range
# indices. It just returns what it can:
print(f"numbers[1:100] = {numbers[1:100]}")  # [20, 30, 40, 50]

# IMPORTANT: Slicing creates a COPY (a new list). Modifying the slice
# does NOT affect the original:
my_slice = numbers[1:3]
my_slice[0] = 999
print(f"Slice modified: {my_slice}, Original intact: {numbers}")


# --- 1.3 Common list methods ---
print("\n--- List Methods ---")
fruits = ["apple", "banana", "cherry"]

fruits.append("date")             # add to end
print(f"After append('date'):    {fruits}")

fruits.insert(1, "avocado")       # insert at index 1
print(f"After insert(1,'avocado'): {fruits}")

fruits.remove("banana")           # remove first occurrence
print(f"After remove('banana'):  {fruits}")

# COMMON MISTAKE with remove():
# If the item doesn't exist, you get a ValueError!
# Use "if item in list:" to check first, or try/except.
# Example:
#   if "mango" in fruits:
#       fruits.remove("mango")

popped = fruits.pop()             # remove & return last element
print(f"After pop():             {fruits}  (popped: {popped})")

popped_at = fruits.pop(0)         # remove & return at index 0
print(f"After pop(0):            {fruits}  (popped: {popped_at})")

nums = [3, 1, 4, 1, 5, 9]
nums.sort()                       # sort in place (ascending)
print(f"Sorted:                  {nums}")

nums.sort(reverse=True)           # sort descending
print(f"Sorted desc:             {nums}")

nums.reverse()                    # reverse the list in place
print(f"Reversed:                {nums}")

print(f"Count of 1:              {nums.count(1)}")
print(f"Index of 5:              {nums.index(5)}")

# extend: add all items from another list
a = [1, 2]
b = [3, 4]
a.extend(b)
print(f"[1,2].extend([3,4]):     {a}")

# COMMON MISTAKE: append vs extend
# append adds ONE item (even if it's a list):
demo = [1, 2]
demo.append([3, 4])
print(f"append([3,4]): {demo}")     # [1, 2, [3, 4]] -- nested!

# extend adds EACH item individually:
demo2 = [1, 2]
demo2.extend([3, 4])
print(f"extend([3,4]): {demo2}")    # [1, 2, 3, 4] -- flat!

# You can also do this with the + operator:
combined = [1, 2] + [3, 4]         # [1, 2, 3, 4]
print(f"[1,2] + [3,4]: {combined}")

# clear: remove all items
demo3 = [1, 2, 3]
demo3.clear()
print(f"After clear(): {demo3}")    # []

# copy: create a shallow copy
original = [1, 2, 3]
copied = original.copy()
copied.append(4)
print(f"Original: {original}, Copy: {copied}")  # Original unchanged


# --- 1.4 Useful built-in functions with lists ---
print("\n--- Built-in functions ---")
scores = [85, 92, 78, 95, 88]
print(f"len(scores)  = {len(scores)}")    # 5
print(f"sum(scores)  = {sum(scores)}")    # 438
print(f"min(scores)  = {min(scores)}")    # 78
print(f"max(scores)  = {max(scores)}")    # 95
print(f"sorted(scores) = {sorted(scores)}")   # returns new sorted list

# IMPORTANT: sorted() returns a NEW list, while .sort() modifies in place.
# sorted() can sort ANY iterable; .sort() is a list-only method.

# Check membership
print(f"92 in scores? {92 in scores}")     # True
print(f"100 in scores? {100 in scores}")   # False

# "in" is very readable and Pythonic. It's the preferred way to check
# if an element exists in a collection.

# Other useful built-ins:
print(f"all > 0?  {all(s > 0 for s in scores)}")    # True (all positive)
print(f"any > 90? {any(s > 90 for s in scores)}")    # True (92 and 95)


# --- 1.5 List comprehensions ---
print("\n--- List Comprehensions ---")
# [expression for item in iterable if condition]
#
# REAL-WORLD ANALOGY:
# "Give me [the square of x] [for each x in 1..5]"
# It reads almost like English!
#
# The general form is:
#   new_list = [what_to_do(item) for item in old_list if condition]

squares = [x ** 2 for x in range(1, 6)]
print(f"Squares: {squares}")                   # [1, 4, 9, 16, 25]

evens = [x for x in range(20) if x % 2 == 0]
print(f"Evens < 20: {evens}")

# Comprehension with transformation
words = ["hello", "world", "python"]
upper_words = [w.upper() for w in words]
print(f"Uppercased: {upper_words}")

# Nested comprehension (flatten a 2D list):
matrix = [[1, 2, 3], [4, 5, 6], [7, 8, 9]]
flat = [num for row in matrix for num in row]
print(f"Flattened matrix: {flat}")

# Comprehension with if-else (note: no "if" at the end here):
labels = ["even" if x % 2 == 0 else "odd" for x in range(6)]
print(f"Labels: {labels}")

# BEGINNER TIP: If your comprehension is hard to read, use a for loop.
# Readability > cleverness.


# --- 1.6 Copying lists: shallow vs deep ---
# This is a subtle but important topic!
print("\n--- Shallow vs Deep Copy ---")

# Shallow copy (3 ways -- all equivalent):
original_list = [1, [2, 3], 4]
shallow1 = original_list.copy()
shallow2 = original_list[:]
shallow3 = list(original_list)

# With a shallow copy, nested objects are SHARED:
shallow1[1][0] = 999
print(f"Original after shallow copy modified: {original_list}")
# [1, [999, 3], 4] -- the nested list was affected!

# For truly independent copies, use deepcopy:
original_list2 = [1, [2, 3], 4]
deep = copy.deepcopy(original_list2)
deep[1][0] = 999
print(f"Original after deep copy modified: {original_list2}")
# [1, [2, 3], 4] -- the original is safe!


# ════════════════════════════════════════════════════════════════════════════
#                             3. TUPLES
# ════════════════════════════════════════════════════════════════════════════
# A tuple is an ordered, IMMUTABLE collection. Once created, you cannot
# add, remove, or change elements. This makes tuples:
# - Safer (data can't be accidentally changed)
# - Faster than lists
# - Usable as dictionary keys (unlike lists)
#
# REAL-WORLD ANALOGY:
# A tuple is like a birth certificate: the data on it (name, date, place)
# is fixed and shouldn't change. You can READ it, but not EDIT it.
#
# WHEN TO USE TUPLES vs LISTS:
# - Use a TUPLE when the data should NOT change (coordinates, RGB colors,
#   database records, function return values)
# - Use a LIST when you need to add/remove/change items
# - If in doubt, start with a list. Switch to a tuple if you realize
#   the data should be fixed.

print("\n" + "=" * 60)
print("                        TUPLES")
print("=" * 60)

# --- 3.1 Creating tuples ---
empty_tuple = ()
single = (42,)                  # NOTE: trailing comma is required for single
point = (3, 5)
rgb = (255, 128, 0)
mixed_tuple = ("hello", 42, 3.14)

print(f"point: {point}")
print(f"rgb:   {rgb}")
print(f"type of single: {type(single)}")   # <class 'tuple'>
print(f"type of (42):   {type((42))}")     # <class 'int'> -- NOT a tuple!

# COMMON MISTAKE: Forgetting the comma for single-element tuples!
# (42)  -> This is just the integer 42 with parentheses (like math)
# (42,) -> THIS is a tuple containing 42
# This is one of the most common Python gotchas for beginners.

# You can also create tuples without parentheses:
coordinates = 3, 5, 7      # Tuple packing
print(f"Without parens: {coordinates}, type: {type(coordinates)}")

# Create a tuple from a list:
from_list = tuple([1, 2, 3])
print(f"From list: {from_list}")


# --- 3.2 Indexing and slicing (same as lists) ---
print(f"\nrgb[0]    = {rgb[0]}")       # 255
print(f"rgb[-1]   = {rgb[-1]}")        # 0
print(f"rgb[0:2]  = {rgb[0:2]}")       # (255, 128)

# IMPORTANT: You CANNOT modify tuple elements:
# rgb[0] = 100   # TypeError: 'tuple' object does not support assignment
# This is the whole point of tuples -- they are IMMUTABLE.

# But what if a tuple CONTAINS a mutable object?
tricky = (1, [2, 3], 4)
tricky[1].append(99)   # This WORKS because the list itself is mutable
print(f"Tricky tuple: {tricky}")  # (1, [2, 3, 99], 4)
# The tuple still points to the same list object; the list's contents changed.


# --- 3.3 Tuple unpacking ---
# You can assign tuple values to multiple variables at once.
# This is one of Python's most elegant features!
print("\n--- Tuple Unpacking ---")
x, y = point
print(f"x={x}, y={y}")

# Swap two variables without a temp variable!
# In most languages: temp = a; a = b; b = temp  (3 lines)
# In Python: just one line!
a, b = 10, 20
a, b = b, a
print(f"After swap: a={a}, b={b}")

# Extended unpacking with * (the "rest" operator)
first, *rest = (1, 2, 3, 4, 5)
print(f"first={first}, rest={rest}")      # first=1, rest=[2, 3, 4, 5]

# You can put * anywhere:
first, *middle, last = (1, 2, 3, 4, 5)
print(f"first={first}, middle={middle}, last={last}")

# Unpacking in function calls:


def show_point(x, y):
    print(f"  Point at ({x}, {y})")


coords = (7, 3)
show_point(*coords)  # The * unpacks the tuple into two arguments

# COMMON MISTAKE: Wrong number of variables
# a, b = (1, 2, 3)   # ValueError: too many values to unpack
# a, b, c = (1, 2)   # ValueError: not enough values to unpack

# Ignoring values with _ (underscore convention):
name, _, age = ("Alice", "unnecessary_data", 25)
print(f"Name: {name}, Age: {age}")  # We don't care about the middle value


# --- 3.4 Tuple methods (only 2!) ---
# Since tuples are immutable, they have very few methods.
# This simplicity is a feature, not a limitation.
print("\n--- Tuple Methods ---")
t = (1, 2, 3, 2, 2, 4)
print(f"count(2): {t.count(2)}")       # 3
print(f"index(3): {t.index(3)}")       # 2 (first occurrence)

# Tuple operations (these create NEW tuples, not modify existing ones):
t1 = (1, 2, 3)
t2 = (4, 5, 6)
print(f"Concatenation: {t1 + t2}")     # (1, 2, 3, 4, 5, 6)
print(f"Repetition:    {t1 * 2}")      # (1, 2, 3, 1, 2, 3)
print(f"Membership:    {2 in t1}")     # True
print(f"Length:         {len(t1)}")     # 3


# --- 3.5 Why use tuples? ---
# 1. As dictionary keys:
#    Lists can't be dict keys (they're mutable), but tuples can!
locations = {
    (40.7128, -74.0060): "New York",
    (41.0082, 28.9784): "Istanbul",
}
print(f"\nLocation at (41.0082, 28.9784): "
      f"{locations[(41.0082, 28.9784)]}")

# 2. Returning multiple values from functions:


def min_max(numbers):
    return min(numbers), max(numbers)    # returns a tuple


low, high = min_max([5, 3, 8, 1, 9])
print(f"min={low}, max={high}")

# 3. Named tuples for readability:
# Regular tuples use numeric indices, which are hard to read:
# point[0], point[1] -- what do 0 and 1 mean?
#
# Named tuples let you use names instead:
# point.x, point.y -- much clearer!

Point = namedtuple("Point", ["x", "y"])
p = Point(3, 5)
print(f"Named tuple: x={p.x}, y={p.y}")

# Named tuples are immutable (like regular tuples) but much more readable.
# They are great for representing simple data objects.

# 4. Tuples are faster than lists:
# When you don't need to modify data, tuples use less memory and
# are slightly faster to create and access.


# --- 3.6 Converting between types ---
print("\n--- Type Conversion ---")
my_list = [1, 2, 3, 4, 5]
my_tuple = tuple(my_list)        # list -> tuple
back_to_list = list(my_tuple)    # tuple -> list
print(f"List:  {my_list}")
print(f"Tuple: {my_tuple}")
print(f"Back:  {back_to_list}")

# Dict from two lists using zip:
keys = ["name", "age", "city"]
values = ["Alice", 25, "Istanbul"]
my_dict = dict(zip(keys, values))
print(f"Dict from zip: {my_dict}")

# Dict to list of tuples and back:
items_list = list(my_dict.items())
print(f"Dict items as list: {items_list}")
back_to_dict = dict(items_list)
print(f"Back to dict: {back_to_dict}")


# ════════════════════════════════════════════════════════════════════════════
#                     4. COMPARISON TABLE
# ════════════════════════════════════════════════════════════════════════════
#
#  Operation          | List          | Dict              | Tuple
# ────────────────────|───────────────|───────────────────|────────────────
#  Create             | [1, 2, 3]     | {"a": 1}          | (1, 2, 3)
#  Access             | lst[0]        | d["key"]          | t[0]
#  Change element     | lst[0] = 99   | d["key"] = 99     | NOT ALLOWED
#  Add element        | .append()     | d["new"] = val    | NOT ALLOWED
#  Remove element     | .remove()     | del d["key"]      | NOT ALLOWED
#  Length             | len(lst)      | len(d)            | len(t)
#  Membership         | x in lst      | key in d          | x in t
#  Can be dict key?   | No            | N/A               | Yes
#  Iteration          | for x in lst  | for k,v in .items | for x in t
#
# PERFORMANCE COMPARISON:
#  Lookup by index    | O(1) fast     | N/A               | O(1) fast
#  Lookup by value    | O(n) slow     | O(1) fast (by key)| O(n) slow
#  Add to end         | O(1) fast     | O(1) fast         | N/A
#  Memory usage       | Medium        | Highest           | Lowest
#
# WHEN TO USE WHAT:
# - Need to modify items?           -> LIST
# - Need key-value lookup?          -> DICT
# - Data should never change?       -> TUPLE
# - Need unique keys with values?   -> DICT
# - Returning multiple values?      -> TUPLE
# - Processing items in order?      -> LIST or TUPLE


# ============================================================================
#                           EXERCISES
# ============================================================================

# ╔═══════════════════════════════════════════════════════════════════════════╗
# ║ EXERCISE 1 - List Operations                                            ║
# ║                                                                         ║
# ║ Given a list of temperatures in Celsius:                                 ║
# ║ temps = [22.5, 18.3, 25.1, 30.0, 15.7, 28.4, 21.9]                    ║
# ║                                                                         ║
# ║ a) Convert all temperatures to Fahrenheit -> F = C * 9/5 + 32           ║
# ║ b) Find the hottest and coldest temperature (in Fahrenheit)              ║
# ║ c) Count how many are above 75 F                                        ║
# ║ d) Calculate the average temperature in Fahrenheit                       ║
# ╚═══════════════════════════════════════════════════════════════════════════╝

print("\n" + "=" * 60)
print("EXERCISE 1 SOLUTION")
print("=" * 60)
temps_c = [22.5, 18.3, 25.1, 30.0, 15.7, 28.4, 21.9]

# a) Convert to Fahrenheit
temps_f = [c * 9/5 + 32 for c in temps_c]
print(f"Fahrenheit: {[round(f, 1) for f in temps_f]}")

# b) Hottest and coldest
print(f"Hottest: {max(temps_f):.1f} F")
print(f"Coldest: {min(temps_f):.1f} F")

# c) Count above 75 F
above_75 = sum(1 for f in temps_f if f > 75)
print(f"Above 75 F: {above_75}")

# You can also do this with len() and a filtered list:
above_75_v2 = len([f for f in temps_f if f > 75])
print(f"Above 75 F (v2): {above_75_v2}")

# d) Average
average_f = sum(temps_f) / len(temps_f)
print(f"Average: {average_f:.1f} F")


# ╔═══════════════════════════════════════════════════════════════════════════╗
# ║ EXERCISE 2 - Student Gradebook (Dictionary)                              ║
# ║                                                                         ║
# ║ Given the following grade data:                                          ║
# ║ gradebook = {                                                            ║
# ║     "Alice": [90, 85, 88],                                              ║
# ║     "Bob":   [72, 68, 75],                                              ║
# ║     "Charlie": [95, 98, 92],                                            ║
# ║     "Diana": [60, 55, 70]                                               ║
# ║ }                                                                        ║
# ║                                                                         ║
# ║ a) Calculate each student's average grade                                ║
# ║ b) Find the student with the highest average                             ║
# ║ c) Find students whose average is below 70 (failing)                     ║
# ║ d) Create a new dict mapping student name -> letter grade                ║
# ║    (A: >=90, B: >=80, C: >=70, D: >=60, F: <60)                        ║
# ╚═══════════════════════════════════════════════════════════════════════════╝

print("\n" + "=" * 60)
print("EXERCISE 2 SOLUTION")
print("=" * 60)
gradebook = {
    "Alice": [90, 85, 88],
    "Bob": [72, 68, 75],
    "Charlie": [95, 98, 92],
    "Diana": [60, 55, 70]
}

# a) Average for each student
averages = {}
for student_name, grades in gradebook.items():
    avg = sum(grades) / len(grades)
    averages[student_name] = round(avg, 1)
    print(f"{student_name}: average = {avg:.1f}")

# b) Highest average
best_student = max(averages, key=averages.get)
print(f"\nBest student: {best_student} ({averages[best_student]})")

# c) Failing students (average < 70)
failing = [name for name, avg in averages.items() if avg < 70]
print(f"Failing: {failing}")

# d) Letter grades


def letter_grade(avg):
    """Convert a numeric average to a letter grade."""
    if avg >= 90:
        return "A"
    elif avg >= 80:
        return "B"
    elif avg >= 70:
        return "C"
    elif avg >= 60:
        return "D"
    else:
        return "F"


letter_grades = {name: letter_grade(avg)
                 for name, avg in averages.items()}
print(f"Letter grades: {letter_grades}")


# ╔═══════════════════════════════════════════════════════════════════════════╗
# ║ EXERCISE 3 - Tuple Coordinate System                                     ║
# ║                                                                         ║
# ║ Given a list of 2D points as tuples:                                     ║
# ║ points = [(1,2), (4,6), (3,1), (7,8), (5,5)]                           ║
# ║                                                                         ║
# ║ a) Calculate the distance of each point from the origin (0,0)            ║
# ║    distance = sqrt(x^2 + y^2)                                           ║
# ║ b) Find the point closest to the origin                                  ║
# ║ c) Find the point farthest from the origin                               ║
# ║ d) Sort points by distance from origin                                   ║
# ╚═══════════════════════════════════════════════════════════════════════════╝

print("\n" + "=" * 60)
print("EXERCISE 3 SOLUTION")
print("=" * 60)

points = [(1, 2), (4, 6), (3, 1), (7, 8), (5, 5)]

# a) Distances
distances = []
for p in points:
    d = math.sqrt(p[0] ** 2 + p[1] ** 2)
    distances.append((p, round(d, 2)))
    print(f"Point {p} -> distance = {d:.2f}")

# b) Closest
closest = min(distances, key=lambda x: x[1])
print(f"\nClosest to origin: {closest[0]} (d={closest[1]})")

# c) Farthest
farthest = max(distances, key=lambda x: x[1])
print(f"Farthest from origin: {farthest[0]} (d={farthest[1]})")

# d) Sort by distance
sorted_points = sorted(distances, key=lambda x: x[1])
print(f"Sorted by distance: {[p for p, d in sorted_points]}")

# You can also do this more concisely with tuple unpacking:
print("\n--- Alternative using math.dist (Python 3.8+) ---")
origin = (0, 0)
sorted_v2 = sorted(points, key=lambda p: math.dist(p, origin))
print(f"Sorted: {sorted_v2}")


# ╔═══════════════════════════════════════════════════════════════════════════╗
# ║ EXERCISE 4 - Word Frequency Analyzer                                     ║
# ║                                                                         ║
# ║ Given: text = "to be or not to be that is the question"                  ║
# ║                                                                         ║
# ║ a) Create a frequency dict of each word                                  ║
# ║ b) Find the most common word                                             ║
# ║ c) Find all words that appear only once                                  ║
# ║ d) Sort words by frequency (descending)                                  ║
# ╚═══════════════════════════════════════════════════════════════════════════╝

print("\n" + "=" * 60)
print("EXERCISE 4 SOLUTION")
print("=" * 60)
text = "to be or not to be that is the question"

# a) Frequency dict
freq = {}
for word in text.split():
    freq[word] = freq.get(word, 0) + 1
print(f"Frequency: {freq}")

# b) Most common
most_common_word = max(freq, key=freq.get)
print(f"Most common: '{most_common_word}' "
      f"({freq[most_common_word]} times)")

# c) Words appearing once
unique_words = [w for w, count in freq.items() if count == 1]
print(f"Unique words: {unique_words}")

# d) Sort by frequency
sorted_words = sorted(
    freq.items(), key=lambda x: x[1], reverse=True
)
print(f"Sorted by freq: {sorted_words}")

# ALTERNATIVE: Using collections.Counter (the Pythonic way)
print("\n--- Alternative with Counter ---")
freq_v2 = Counter(text.split())
print(f"Counter: {freq_v2}")
print(f"Most common 3: {freq_v2.most_common(3)}")
