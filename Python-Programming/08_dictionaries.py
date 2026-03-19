"""
=============================================================================
                      DICTIONARIES IN PYTHON
=============================================================================
A dictionary stores KEY:VALUE pairs. You look up values by their key,
not by position. Keys must be unique and immutable.

| Type  | Mutable? | Ordered? | Duplicates? | Syntax       |
|-------|----------|----------|-------------|--------------|
| dict  | Yes      | Yes*     | Keys: No    | {"a": 1}     |

* Dicts are insertion-ordered since Python 3.7+

REAL-WORLD ANALOGIES:
- Like a real dictionary: look up a WORD (key) to find its
  DEFINITION (value).
- Like a phone book: look up a NAME (key) to find a NUMBER (value).
- Like a database row: each field name (key) has a value.
=============================================================================
"""

from collections import Counter


# ════════════════════════════════════════════════════════════════════════════
#                           2. DICTIONARIES
# ════════════════════════════════════════════════════════════════════════════
# A dictionary stores key-value pairs. Keys must be unique and immutable
# (strings, numbers, tuples). Values can be anything.
#
# REAL-WORLD ANALOGY:
# A dictionary is like a real dictionary book: you look up a WORD (key)
# to find its DEFINITION (value). Or like a phone book: look up a NAME
# to find a PHONE NUMBER.
#
# WHY DICTIONARIES MATTER:
# They give you O(1) lookup time -- looking up a key is almost instant,
# regardless of whether the dict has 10 items or 10 million items.
# Lists, by contrast, need to check each element one by one (O(n)).

print("\n" + "=" * 60)
print("                     DICTIONARIES")
print("=" * 60)

# --- 2.1 Creating dictionaries ---
empty_dict = {}
student = {
    "name": "Alice",
    "age": 21,
    "grades": [85, 92, 78]
}
print(f"student: {student}")

# dict() constructor -- useful when keys are simple strings
config = dict(host="localhost", port=8080, debug=True)
print(f"config:  {config}")

# From a list of tuples:
pairs = [("a", 1), ("b", 2), ("c", 3)]
dict_from_pairs = dict(pairs)
print(f"From pairs: {dict_from_pairs}")

# Using dict.fromkeys() to create a dict with default values:
default_scores = dict.fromkeys(["Alice", "Bob", "Charlie"], 0)
print(f"Default scores: {default_scores}")


# --- 2.2 Accessing values ---
print(f"\nstudent['name']  = {student['name']}")

# .get() is safer: returns None (or a default) if key doesn't exist
print(f"student.get('age')      = {student.get('age')}")
print(f"student.get('email', 'N/A') = {student.get('email', 'N/A')}")

# COMMON MISTAKE: Using [] for a key that might not exist
# student['email']  -> KeyError! Program crashes.
# student.get('email')  -> Returns None. Program continues.
#
# RULE OF THUMB: Use [] when you're SURE the key exists.
# Use .get() when the key MIGHT not exist.

# Check if a key exists:
print(f"'name' in student? {'name' in student}")      # True
print(f"'email' in student? {'email' in student}")     # False


# --- 2.3 Adding, updating, deleting ---
print("\n--- Modifying dicts ---")
student["email"] = "alice@mail.com"       # add new key
student["age"] = 22                        # update existing key
print(f"After update: {student}")

del student["email"]                       # delete a key
print(f"After del:    {student}")

removed = student.pop("age")              # remove and return value
print(f"After pop:    {student}  (removed: {removed})")

# pop with default (avoids KeyError if key missing):
safe_remove = student.pop("nonexistent", "not found")
print(f"Safe pop: {safe_remove}")

# popitem() removes and returns the LAST inserted key-value pair:
demo_dict = {"x": 1, "y": 2, "z": 3}
last_item = demo_dict.popitem()
print(f"popitem(): removed {last_item}, remaining: {demo_dict}")


# --- 2.4 Dictionary methods ---
print("\n--- Dict Methods ---")
person = {"name": "Bob", "age": 30, "city": "Istanbul"}

print(f"keys():   {list(person.keys())}")
print(f"values(): {list(person.values())}")
print(f"items():  {list(person.items())}")

# Iterating over a dictionary
print("\nIterating:")
for key, value in person.items():
    print(f"  {key} -> {value}")

# You can also iterate over just keys (default) or just values:
# for key in person:           # iterates over keys
# for value in person.values():  # iterates over values

# update: merge another dict
person.update({"age": 31, "job": "engineer"})
print(f"After update: {person}")

# In Python 3.9+, you can also merge dicts with |
# merged = dict1 | dict2

# setdefault: get value if exists, otherwise set and return default
person.setdefault("country", "Turkey")
print(f"After setdefault: {person}")

# WHY setdefault is useful:
# Without it, you'd need:
#   if "country" not in person:
#       person["country"] = "Turkey"
# setdefault does both in one line.


# --- 2.5 Dictionary comprehension ---
print("\n--- Dict Comprehension ---")
# {key_expr: value_expr for item in iterable}
squared_dict = {x: x ** 2 for x in range(1, 6)}
print(f"Squared dict: {squared_dict}")

# Inverting a dictionary (swap keys and values)
original = {"a": 1, "b": 2, "c": 3}
inverted = {v: k for k, v in original.items()}
print(f"Inverted:     {inverted}")

# Filtering with dict comprehension:
scores_dict = {"Alice": 85, "Bob": 92, "Charlie": 55, "Diana": 78}
passing = {name: score for name, score in scores_dict.items()
           if score >= 60}
print(f"Passing students: {passing}")

# Transforming values:
upper_keys = {k.upper(): v for k, v in original.items()}
print(f"Upper keys: {upper_keys}")


# --- 2.6 Counting with dictionaries ---
# This is one of the MOST common patterns you'll use in real code.
print("\n--- Counting Pattern ---")
sentence = "the cat sat on the mat the cat"
word_count = {}
for word in sentence.split():
    word_count[word] = word_count.get(word, 0) + 1
print(f"Word counts: {word_count}")

# HOW THIS WORKS step by step:
# word_count.get("the", 0) returns 0 if "the" isn't in the dict yet
# Then we add 1, so word_count["the"] = 0 + 1 = 1
# Next time "the" appears: word_count.get("the", 0) returns 1
# So word_count["the"] = 1 + 1 = 2

# You can also do this with collections.Counter (imported at the top):
word_count_v2 = Counter(sentence.split())
print(f"Using Counter: {dict(word_count_v2)}")
print(f"Most common 2: {word_count_v2.most_common(2)}")


# --- 2.7 Nested dictionaries ---
# Dictionaries can contain other dictionaries -- very common for
# representing structured data (like JSON from web APIs).
print("\n--- Nested Dictionaries ---")
school = {
    "class_a": {
        "teacher": "Ms. Smith",
        "students": ["Alice", "Bob"],
        "room": 101
    },
    "class_b": {
        "teacher": "Mr. Jones",
        "students": ["Charlie", "Diana"],
        "room": 102
    }
}

# Accessing nested values:
print(f"Class A teacher: {school['class_a']['teacher']}")
print(f"Class B students: {school['class_b']['students']}")

# Iterating over nested dict:
for class_name, info in school.items():
    print(f"  {class_name}: {info['teacher']} "
          f"in room {info['room']}")


# ============================================================================
#                           EXERCISES
# ============================================================================

"""
EXERCISE 1 - Phone Book
Create a dictionary-based phone book:
  - Add 5 contacts (name: phone number)
  - Search for a contact by name
  - Delete a contact
  - Print all contacts sorted by name

EXERCISE 2 - Word Frequency Counter
Given: text = "to be or not to be that is the question"
  a) Create a frequency dictionary (word -> count)
  b) Find the most common word
  c) Find words that appear exactly once
  d) Sort words by frequency (highest first)

EXERCISE 3 - Student Grades
Create a dict mapping student names to lists of grades:
  grades = {"Alice": [90, 85, 92], "Bob": [78, 88, 76], ...}
  a) Calculate each student's average
  b) Find the student with the highest average
  c) Find all students with average above 85

EXERCISE 4 - Inventory System
Create a product inventory dict:
  inventory = {"apple": {"price": 1.5, "stock": 50}, ...}
  a) Add a new product
  b) Update the stock of an existing product
  c) Calculate total inventory value (price * stock for all)
  d) Find products that are low stock (< 10)

EXERCISE 5 - Dict Comprehension Challenge
  a) Create {n: n**3} for n in 1-10 (cubes)
  b) Invert a dictionary (swap keys and values)
  c) Merge two dicts, keeping the higher value for duplicate keys
"""
