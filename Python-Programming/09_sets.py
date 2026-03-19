"""
==============================================================================
                        PYTHON SETS - COMPLETE GUIDE
==============================================================================

Sets are one of Python's four built-in collection types. They are incredibly
useful for working with unique data, performing mathematical set operations,
and optimizing membership tests. This lesson covers everything you need
to know about sets, from creation to advanced operations.

Topics Covered:
    1. What is a Set?
    2. Adding and Removing Elements
    3. Set Operations (Union, Intersection, Difference, Symmetric Difference)
    4. Set Comparisons
    5. Practical Use Cases
    6. Performance
    7. Exercises

==============================================================================
"""

# ============================================================================
# SECTION 1: WHAT IS A SET?
# ============================================================================

# A set is an UNORDERED collection of UNIQUE elements.
# Think of it like a bag of unique marbles. You can toss marbles in,
# but if you try to add a marble that already exists, the bag ignores it.
# When you reach in and grab one, you don't know which one you'll get
# because there's no order.

# Real-world analogy #1: A GUEST LIST with no duplicates.
# If you invite "Ali" twice, the guest list still only shows "Ali" once.

# Real-world analogy #2: A BAG OF UNIQUE MARBLES.
# Each marble has a distinct color. You can't have two red marbles.
# When you grab one without looking, you get a random one.

# Real-world analogy #3: A STAMP COLLECTION.
# Each stamp in the collection is unique. If you already have a stamp
# from France, adding another France stamp doesn't change the collection.

# --- Creating Sets ---

# Method 1: Using curly braces with values
fruits = {"apple", "banana", "cherry"}
print("Method 1 - curly braces:", fruits)

# Method 2: Using the set() constructor
colors = set(["red", "green", "blue"])
print("Method 2 - set() from list:", colors)

# Method 3: set() from a string (each CHARACTER becomes an element)
letters = set("hello")
print("Method 3 - set('hello'):", letters)
# Output: {'h', 'e', 'l', 'o'} -- notice only ONE 'l'!

# Method 4: set() from a tuple
numbers = set((1, 2, 3, 4, 5))
print("Method 4 - set from tuple:", numbers)

# Method 5: set() from a range
range_set = set(range(1, 6))
print("Method 5 - set from range:", range_set)

print()

# *** CRITICAL WARNING ***
# {} does NOT create an empty set! It creates an empty DICTIONARY!
# This is one of the most common Python gotchas.

empty_dict = {}
empty_set = set()

print("Type of {}:", type(empty_dict))       # <class 'dict'>
print("Type of set():", type(empty_set))     # <class 'set'>

# ALWAYS use set() to create an empty set!

print()

# --- Duplicates Are Automatically Removed ---
# This is a CORE property of sets: every element is unique.

numbers_with_dupes = {1, 2, 2, 3, 3, 3, 4, 4, 4, 4}
print("Duplicates removed:", numbers_with_dupes)
# Output: {1, 2, 3, 4}

names = set(["Ali", "Veli", "Ali", "Ayse", "Veli"])
print("Unique names:", names)
# Output: {'Ali', 'Veli', 'Ayse'}

# --- Sets Are UNORDERED ---
# There is NO guaranteed order. You cannot access elements by index.
# This will cause an error:
# print(fruits[0])  # TypeError: 'set' object is not subscriptable

# You CAN iterate over them, but the order may change between runs:
print("Iterating over fruits:")
for fruit in fruits:
    print(f"  - {fruit}")

print()

# --- What Can Be in a Set? ---
# Only HASHABLE (immutable) items can be set elements.
# This means: int, float, str, tuple, bool, frozenset
# This means NOT: list, dict, set (mutable types)

valid_set = {1, 2.5, "hello", (1, 2), True, frozenset({1, 2})}
print("Valid set with mixed types:", valid_set)

# These would cause errors:
# invalid_set = {[1, 2, 3]}           # TypeError: unhashable type: 'list'
# invalid_set = {{"key": "value"}}    # TypeError: unhashable type: 'dict'
# invalid_set = {{1, 2, 3}}           # TypeError: unhashable type: 'set'

# WHY? Because sets use a hash table internally. Each element needs a
# hash value, and mutable objects can't have a reliable hash since their
# contents can change.

# Tuples are OK because they're immutable:
coordinates = {(0, 0), (1, 1), (2, 2)}
print("Set of tuples:", coordinates)

# But tuples containing mutable items are NOT OK:
# bad_tuple_set = {([1, 2], [3, 4])}  # TypeError: unhashable type: 'list'

print()

# --- frozenset: The Immutable Set ---
# A frozenset is like a set, but you can't modify it after creation.
# Think of it as a "frozen" or "locked" set.
# Since it's immutable, it CAN be used as a set element or dict key!

# Real-world analogy: A set is a whiteboard (you can erase and rewrite).
# A frozenset is a printed poster (permanent, can't change).

frozen = frozenset([1, 2, 3, 4, 5])
print("Frozenset:", frozen)
print("Type:", type(frozen))

# You can't modify a frozenset:
# frozen.add(6)     # AttributeError: 'frozenset' object has no attribute 'add'
# frozen.remove(1)  # AttributeError

# But you CAN use it as a set element:
set_of_frozensets = {frozenset({1, 2}), frozenset({3, 4})}
print("Set of frozensets:", set_of_frozensets)

# And as a dictionary key:
frozen_dict = {frozenset({1, 2}): "pair one", frozenset({3, 4}): "pair two"}
print("Dict with frozenset keys:", frozen_dict)

# frozenset supports all the same READ operations (union, intersection, etc.)
# but none of the WRITE operations (add, remove, etc.)
print("Frozenset union:", frozen | frozenset({6, 7}))
print("Frozenset intersection:", frozen & frozenset({3, 4, 5, 6}))

print()

# --- Set Size and Membership ---
animals = {"cat", "dog", "bird", "fish"}
print("Number of animals:", len(animals))
print("Is 'cat' in the set?", "cat" in animals)       # True
print("Is 'lion' in the set?", "lion" in animals)      # False
print("Is 'lion' NOT in the set?", "lion" not in animals)  # True


# ============================================================================
# SECTION 2: ADDING AND REMOVING ELEMENTS
# ============================================================================

print("\n" + "=" * 60)
print("SECTION 2: ADDING AND REMOVING ELEMENTS")
print("=" * 60 + "\n")

# --- add(item) ---
# Adds a SINGLE element to the set. If already present, does nothing.
# Analogy: Trying to add a guest to the guest list. If they're already
# on the list, nothing changes.

my_set = {1, 2, 3}
print("Before add:", my_set)

my_set.add(4)
print("After add(4):", my_set)  # {1, 2, 3, 4}

my_set.add(2)  # 2 already exists, no change
print("After add(2) (duplicate):", my_set)  # {1, 2, 3, 4}

my_set.add("hello")
print("After add('hello'):", my_set)  # {1, 2, 3, 4, 'hello'}

print()

# --- update(iterable) ---
# Adds MULTIPLE elements from any iterable (list, tuple, string, set, etc.)
# Analogy: Merging another guest list into yours.

my_set = {1, 2, 3}
print("Before update:", my_set)

my_set.update([4, 5, 6])
print("After update([4, 5, 6]):", my_set)  # {1, 2, 3, 4, 5, 6}

my_set.update((7, 8), {9, 10})  # Multiple iterables at once!
print("After update with tuple and set:", my_set)

my_set.update("abc")  # Each character is added
print("After update('abc'):", my_set)

# update with duplicates -- they're simply ignored
my_set.update([1, 2, 3, 100])
print("After update with some duplicates:", my_set)

print()

# --- remove(item) ---
# Removes the specified element. RAISES KeyError if not found!
# Analogy: Demanding a specific book from a library. If the book
# doesn't exist, the librarian throws an error (literally!).

my_set = {"apple", "banana", "cherry", "date"}
print("Before remove:", my_set)

my_set.remove("banana")
print("After remove('banana'):", my_set)

# This would raise KeyError:
# my_set.remove("mango")  # KeyError: 'mango'

# Safe way to use remove:
if "mango" in my_set:
    my_set.remove("mango")
else:
    print("'mango' not found, skipping remove")

print()

# --- discard(item) ---
# Removes the specified element. Does NOTHING if not found (no error).
# Analogy: Politely asking to remove a guest. If they're not on the list,
# nobody complains. It's the "gentle" version of remove.

my_set = {"apple", "banana", "cherry", "date"}
print("Before discard:", my_set)

my_set.discard("banana")
print("After discard('banana'):", my_set)

my_set.discard("mango")  # No error! Nothing happens.
print("After discard('mango') (not found):", my_set)

# RULE OF THUMB:
# Use remove() when the element MUST exist (you want to know if it doesn't)
# Use discard() when you don't care if the element exists or not

print()

# --- pop() ---
# Removes and returns an ARBITRARY element.
# Raises KeyError if the set is empty.
# Analogy: Reaching into the bag of marbles blindfolded and grabbing one.

my_set = {"red", "green", "blue", "yellow"}
print("Before pop:", my_set)

popped = my_set.pop()
print(f"Popped element: '{popped}'")
print("After pop:", my_set)

popped2 = my_set.pop()
print(f"Popped again: '{popped2}'")
print("After second pop:", my_set)

# Popping from an empty set:
# empty = set()
# empty.pop()  # KeyError: 'pop from an empty set'

print()

# --- clear() ---
# Removes ALL elements from the set.
# Analogy: Dumping all marbles out of the bag.

my_set = {1, 2, 3, 4, 5}
print("Before clear:", my_set)
my_set.clear()
print("After clear:", my_set)  # set()
print("Length after clear:", len(my_set))  # 0

print()

# --- copy() ---
# Creates a shallow copy of the set.
original = {1, 2, 3}
copied = original.copy()
copied.add(4)
print("Original:", original)  # {1, 2, 3} -- unchanged
print("Copied:", copied)      # {1, 2, 3, 4}


# ============================================================================
# SECTION 3: SET OPERATIONS (THE KEY SECTION)
# ============================================================================

print("\n" + "=" * 60)
print("SECTION 3: SET OPERATIONS")
print("=" * 60 + "\n")

# Set operations are the mathematical heart of sets.
# They let you combine, compare, and analyze collections of data.
# Every operation has BOTH an operator form and a method form.

# Let's define two sets for our examples:
A = {1, 2, 3, 4, 5}
B = {4, 5, 6, 7, 8}
print(f"A = {A}")
print(f"B = {B}")
print()

# -------------------------------------------------------
# UNION: A | B  or  A.union(B)
# "Give me EVERYTHING from BOTH sets"
# -------------------------------------------------------
#
# Venn Diagram:
#   ( A A A [A&B] B B B )
#   ^^^^^^^^^^^^^^^^^^^^^^^^  <-- ALL of this is the union
#
#   Imagine two overlapping circles. The union is the
#   ENTIRE area covered by BOTH circles combined.

union_op = A | B
union_method = A.union(B)
print("Union (A | B):", union_op)
print("Union (A.union(B)):", union_method)
# Output: {1, 2, 3, 4, 5, 6, 7, 8}

# Practical example: Combining two guest lists
party1_guests = {"Ali", "Veli", "Ayse", "Fatma"}
party2_guests = {"Mehmet", "Ayse", "Zeynep", "Ali"}
all_guests = party1_guests | party2_guests
print("\nAll unique guests:", all_guests)

# Union of multiple sets:
C = {10, 11}
multi_union = A | B | C
print("Union of three sets:", multi_union)

# The method form can take multiple arguments:
multi_union2 = A.union(B, C, {20, 21})
print("Union via method (multiple args):", multi_union2)

print()

# -------------------------------------------------------
# INTERSECTION: A & B  or  A.intersection(B)
# "Give me ONLY what's in BOTH sets"
# -------------------------------------------------------
#
# Venn Diagram:
#   ( A A A [A&B] B B B )
#              ^^^^  <-- ONLY the overlap is the intersection
#
#   The intersection is the area where both circles OVERLAP.

intersection_op = A & B
intersection_method = A.intersection(B)
print("Intersection (A & B):", intersection_op)
print("Intersection (A.intersection(B)):", intersection_method)
# Output: {4, 5}

# Practical example: Finding common friends
alice_friends = {"Bob", "Charlie", "David", "Eve"}
bob_friends = {"Alice", "Charlie", "Frank", "Eve"}
common_friends = alice_friends & bob_friends
print("\nCommon friends:", common_friends)  # {'Charlie', 'Eve'}

# Practical example: Students in BOTH classes
math_students = {"Ali", "Veli", "Ayse", "Fatma", "Mehmet"}
science_students = {"Ayse", "Zeynep", "Mehmet", "Can"}
both_classes = math_students & science_students
print("Students in both math AND science:", both_classes)

# Intersection of multiple sets:
X = {1, 2, 3, 4}
Y = {2, 3, 4, 5}
Z = {3, 4, 5, 6}
print("Intersection of X, Y, Z:", X & Y & Z)  # {3, 4}

print()

# -------------------------------------------------------
# DIFFERENCE: A - B  or  A.difference(B)
# "Give me what's in A but NOT in B"
# -------------------------------------------------------
#
# Venn Diagram:
#   ( A A A [A&B] B B B )
#     ^^^^^  <-- ONLY the left part (A without the overlap)
#
#   Think of it as "A minus whatever B has."
#   ORDER MATTERS! A - B is different from B - A!

diff_AB = A - B
diff_BA = B - A
print("Difference (A - B):", diff_AB)  # {1, 2, 3}
print("Difference (B - A):", diff_BA)  # {6, 7, 8}
print("A.difference(B):", A.difference(B))

# Practical example: Who's only at party 1?
only_party1 = party1_guests - party2_guests
only_party2 = party2_guests - party1_guests
print("\nOnly at party 1:", only_party1)
print("Only at party 2:", only_party2)

# Practical example: Finding new visitors
yesterday_visitors = {"Ali", "Veli", "Ayse"}
today_visitors = {"Veli", "Mehmet", "Zeynep"}
new_today = today_visitors - yesterday_visitors
print("New visitors today:", new_today)  # {'Mehmet', 'Zeynep'}
returning = today_visitors & yesterday_visitors
print("Returning visitors:", returning)  # {'Veli'}

print()

# -------------------------------------------------------
# SYMMETRIC DIFFERENCE: A ^ B  or  A.symmetric_difference(B)
# "Give me what's in ONE set but NOT BOTH"
# -------------------------------------------------------
#
# Venn Diagram:
#   ( A A A [A&B] B B B )
#     ^^^^^         ^^^^^  <-- Both sides WITHOUT the overlap
#
#   It's like "everything EXCEPT what they have in common."
#   It's the opposite of intersection!
#   Also equivalent to: (A | B) - (A & B)
#   Or: (A - B) | (B - A)

sym_diff_op = A ^ B
sym_diff_method = A.symmetric_difference(B)
print("Symmetric Difference (A ^ B):", sym_diff_op)
# Output: {1, 2, 3, 6, 7, 8}

print("Symmetric Difference (method):", sym_diff_method)

# Verify it's the same as (A | B) - (A & B):
manual_sym_diff = (A | B) - (A & B)
print("Manual symmetric diff:", manual_sym_diff)
print("Are they equal?", sym_diff_op == manual_sym_diff)  # True

# Practical example: Items that only one store sells
store_a_products = {"laptop", "phone", "tablet", "headphones"}
store_b_products = {"phone", "watch", "headphones", "speaker"}
exclusive_products = store_a_products ^ store_b_products
print("\nProducts sold by only one store:", exclusive_products)

print()

# -------------------------------------------------------
# IN-PLACE (AUGMENTED) SET OPERATIONS
# -------------------------------------------------------
# These modify the set directly instead of creating a new one.

# |= (update / union in-place)
my_set = {1, 2, 3}
my_set |= {3, 4, 5}
print("After |= (union update):", my_set)  # {1, 2, 3, 4, 5}

# &= (intersection_update)
my_set = {1, 2, 3, 4, 5}
my_set &= {2, 3, 4, 6, 7}
print("After &= (intersection update):", my_set)  # {2, 3, 4}

# -= (difference_update)
my_set = {1, 2, 3, 4, 5}
my_set -= {3, 4}
print("After -= (difference update):", my_set)  # {1, 2, 5}

# ^= (symmetric_difference_update)
my_set = {1, 2, 3, 4}
my_set ^= {3, 4, 5, 6}
print("After ^= (sym diff update):", my_set)  # {1, 2, 5, 6}

print()

# -------------------------------------------------------
# SUMMARY TABLE OF SET OPERATIONS
# -------------------------------------------------------
#
# Operation             | Operator | Method                        | Meaning
# ----------------------|----------|-------------------------------|--------
# Union                 | A | B    | A.union(B)                    | All
# Intersection          | A & B    | A.intersection(B)             | Common
# Difference            | A - B    | A.difference(B)               | In A not B
# Symmetric Difference  | A ^ B    | A.symmetric_difference(B)     | Not both
# Union update          | A |= B   | A.update(B)                   | All (mod)
# Intersection update   | A &= B   | A.intersection_update(B)      | Common (mod)
# Difference update     | A -= B   | A.difference_update(B)        | In A not B (mod)
# Sym diff update       | A ^= B   | A.symmetric_difference_update | Not both (mod)


# ============================================================================
# SECTION 4: SET COMPARISONS
# ============================================================================

print("\n" + "=" * 60)
print("SECTION 4: SET COMPARISONS")
print("=" * 60 + "\n")

# --- issubset(): Is A contained entirely within B? ---
# A.issubset(B) or A <= B
# Analogy: "Are ALL students in my class also in the school?"

small = {1, 2, 3}
big = {1, 2, 3, 4, 5}

print(f"small = {small}")
print(f"big = {big}")
print()

print("small.issubset(big):", small.issubset(big))   # True
print("small <= big:", small <= big)                   # True
print("big.issubset(small):", big.issubset(small))     # False
print("big <= small:", big <= small)                   # False

# A set is ALWAYS a subset of itself:
print("small <= small:", small <= small)               # True

# Strict subset: < (must be a subset AND not equal)
print("small < big:", small < big)                     # True
print("small < small:", small < small)                 # False (equal!)

print()

# --- issuperset(): Does A contain all of B? ---
# A.issuperset(B) or A >= B
# Analogy: "Does my library contain ALL the books on the reading list?"

print("big.issuperset(small):", big.issuperset(small))  # True
print("big >= small:", big >= small)                     # True
print("small >= big:", small >= big)                     # False

# Strict superset:
print("big > small:", big > small)                       # True
print("big > big:", big > big)                           # False

print()

# --- isdisjoint(): Do A and B have NO elements in common? ---
# Analogy: "Do these two friend groups have ZERO overlap?"

set_x = {1, 2, 3}
set_y = {4, 5, 6}
set_z = {3, 4, 5}

print(f"set_x = {set_x}")
print(f"set_y = {set_y}")
print(f"set_z = {set_z}")
print()

print("x and y disjoint?", set_x.isdisjoint(set_y))  # True (no overlap)
print("x and z disjoint?", set_x.isdisjoint(set_z))  # False (3 is common)
print("y and z disjoint?", set_y.isdisjoint(set_z))  # False (4, 5 common)

print()

# --- Practical comparison examples ---

# Example: Checking if a user has all required permissions
required_permissions = {"read", "write", "execute"}
user_permissions = {"read", "write", "execute", "admin", "delete"}

has_all_perms = required_permissions <= user_permissions
print("User has all required permissions:", has_all_perms)  # True

limited_user = {"read", "write"}
has_all_perms2 = required_permissions <= limited_user
print("Limited user has all perms:", has_all_perms2)  # False
missing = required_permissions - limited_user
print("Missing permissions:", missing)  # {'execute'}

# Example: Checking if two groups have any overlap
team_a = {"Alice", "Bob", "Charlie"}
team_b = {"David", "Eve", "Frank"}
team_c = {"Charlie", "Eve", "Grace"}

print("\nTeam A and B disjoint (no overlap)?", team_a.isdisjoint(team_b))
print("Team A and C disjoint (no overlap)?", team_a.isdisjoint(team_c))


# ============================================================================
# SECTION 5: PRACTICAL USE CASES
# ============================================================================

print("\n" + "=" * 60)
print("SECTION 5: PRACTICAL USE CASES")
print("=" * 60 + "\n")

# -------------------------------------------------------
# USE CASE 1: Removing duplicates from a list
# This is THE most common use of sets in real code!
# -------------------------------------------------------

shopping_list = [
    "milk", "eggs", "bread", "milk", "butter",
    "eggs", "cheese", "bread", "milk"
]
print("Original list:", shopping_list)
print("Count:", len(shopping_list))

unique_items = list(set(shopping_list))
print("Unique items:", unique_items)
print("Count:", len(unique_items))

# WARNING: Converting to set and back loses the original order!
# To preserve order, use dict.fromkeys() instead:
ordered_unique = list(dict.fromkeys(shopping_list))
print("Unique (order preserved):", ordered_unique)

print()

# Example: Removing duplicate numbers
numbers = [3, 1, 4, 1, 5, 9, 2, 6, 5, 3, 5]
unique_numbers = sorted(set(numbers))
print("Original numbers:", numbers)
print("Unique sorted:", unique_numbers)

print()

# -------------------------------------------------------
# USE CASE 2: Fast membership testing
# x in set is O(1) -- constant time, regardless of set size
# x in list is O(n) -- linear time, slower as list grows
# -------------------------------------------------------

# Imagine checking if a username is taken from a list of 1 million users.
# With a list: Python checks each element one by one. SLOW.
# With a set: Python computes the hash and jumps right to it. FAST.

import time  # noqa: E402 (placed here near its usage for teaching clarity)

# Create a large collection
large_list = list(range(1_000_000))
large_set = set(range(1_000_000))

# Test membership for an element near the end
target = 999_999

# Time the list lookup
start = time.time()
for _ in range(1000):
    _ = target in large_list
list_time = time.time() - start

# Time the set lookup
start = time.time()
for _ in range(1000):
    _ = target in large_set
set_time = time.time() - start

print(f"List lookup (1000x): {list_time:.4f} seconds")
print(f"Set lookup  (1000x): {set_time:.4f} seconds")
print(f"Set is ~{list_time / max(set_time, 0.0001):.0f}x faster!")

print()

# -------------------------------------------------------
# USE CASE 3: Finding unique / common / different items
# -------------------------------------------------------

# Example: Comparing two text documents' words
doc1_words = set("the quick brown fox jumps over the lazy dog".split())
doc2_words = set("the fast brown cat leaps over the sleepy dog".split())

print("Document 1 words:", doc1_words)
print("Document 2 words:", doc2_words)
print()

common_words = doc1_words & doc2_words
print("Words in BOTH docs:", common_words)

only_doc1 = doc1_words - doc2_words
print("Words ONLY in doc 1:", only_doc1)

only_doc2 = doc2_words - doc1_words
print("Words ONLY in doc 2:", only_doc2)

all_unique_words = doc1_words | doc2_words
print("ALL unique words:", all_unique_words)

print()

# Example: Finding which students passed all exams
exam1_passed = {"Ali", "Veli", "Ayse", "Fatma", "Mehmet"}
exam2_passed = {"Ali", "Ayse", "Zeynep", "Can", "Mehmet"}
exam3_passed = {"Ali", "Ayse", "Mehmet", "Deniz"}

passed_all = exam1_passed & exam2_passed & exam3_passed
print("Passed ALL exams:", passed_all)

passed_at_least_one = exam1_passed | exam2_passed | exam3_passed
print("Passed at least one:", passed_at_least_one)

failed_all = (
    passed_at_least_one
    - exam1_passed
    - exam2_passed
    - exam3_passed
)
# Actually, nobody can fail all if they're in passed_at_least_one.
# Let's check who only passed one exam:
only_exam1 = exam1_passed - exam2_passed - exam3_passed
print("Only passed exam 1:", only_exam1)

print()

# -------------------------------------------------------
# USE CASE 4: Set Comprehension
# Just like list comprehension, but with curly braces!
# -------------------------------------------------------

# Basic set comprehension
squares = {x**2 for x in range(10)}
print("Squares:", squares)

# With condition
even_squares = {x**2 for x in range(10) if x % 2 == 0}
print("Even squares:", even_squares)

# Extracting unique first letters from a list of words
words = ["apple", "avocado", "banana", "blueberry", "cherry", "coconut"]
first_letters = {word[0] for word in words}
print("Unique first letters:", first_letters)

# Finding unique lengths of words
word_lengths = {len(word) for word in words}
print("Unique word lengths:", word_lengths)

# Set comprehension to filter and transform
data = [1, -2, 3, -4, 5, -6, 3, -2, 1]
positive_unique = {abs(x) for x in data}
print("Unique absolute values:", positive_unique)

print()

# -------------------------------------------------------
# USE CASE 5: Data Validation
# -------------------------------------------------------

# Check if input contains only valid characters
valid_chars = set("0123456789.-")
user_input = "123.45"
is_valid = set(user_input) <= valid_chars
print(f"Is '{user_input}' a valid number format? {is_valid}")

bad_input = "12.3.45abc"
is_valid2 = set(bad_input) <= valid_chars
print(f"Is '{bad_input}' a valid number format? {is_valid2}")

# Check for required fields in a form
required_fields = {"name", "email", "password"}
submitted_fields = {"name", "email", "password", "phone"}
all_present = required_fields <= submitted_fields
print(f"\nAll required fields present? {all_present}")

partial_submission = {"name", "email"}
all_present2 = required_fields <= partial_submission
missing_fields = required_fields - partial_submission
print(f"All required fields present? {all_present2}")
print(f"Missing fields: {missing_fields}")


# ============================================================================
# SECTION 6: PERFORMANCE
# ============================================================================

print("\n" + "=" * 60)
print("SECTION 6: PERFORMANCE")
print("=" * 60 + "\n")

# --- Why Are Sets So Fast? ---
#
# Sets use a HASH TABLE internally. Here's a simplified explanation:
#
# Imagine a library with 1000 books. You need to find "Python Crash Course".
#
# WITH A LIST (like searching shelf by shelf):
#   You start at shelf 1, check each book, move to shelf 2...
#   On average, you check 500 books before finding it.
#   This is O(n) -- time grows linearly with the number of items.
#
# WITH A SET (like having a catalog with shelf numbers):
#   You look up "Python Crash Course" in the catalog.
#   The catalog tells you: "Shelf 42, Position 7."
#   You go directly there. Done in one step!
#   This is O(1) -- time is constant regardless of collection size.
#
# HOW? Python computes a "hash" of each value -- a number that acts
# like an address. When you ask "is X in the set?", Python computes
# the hash of X and jumps directly to that spot.
#
# hash("apple")  ->  some number  ->  position in hash table
# hash(42)       ->  some number  ->  position in hash table

# You can see hash values:
print("hash('apple'):", hash("apple"))
print("hash(42):", hash(42))
print("hash((1, 2, 3)):", hash((1, 2, 3)))

print()

# --- When to Use Set vs List ---
#
# USE A SET WHEN:
# - You need unique elements only
# - You need fast membership testing (x in collection)
# - You need set operations (union, intersection, etc.)
# - Order doesn't matter
# - You're removing duplicates
#
# USE A LIST WHEN:
# - You need to maintain order
# - You need duplicate elements
# - You need to access elements by index
# - You need to slice the collection
# - You need to store unhashable items (lists, dicts)

# Quick comparison table (printed for reference):
print("=" * 60)
print(f"{'Feature':<25} {'List':<15} {'Set':<15}")
print("-" * 60)
print(f"{'Ordered':<25} {'Yes':<15} {'No':<15}")
print(f"{'Duplicates':<25} {'Allowed':<15} {'Not allowed':<15}")
print(f"{'Indexing':<25} {'Yes [i]':<15} {'No':<15}")
print(f"{'Membership (in)':<25} {'O(n) slow':<15} {'O(1) fast':<15}")
print(f"{'Mutable':<25} {'Yes':<15} {'Yes':<15}")
print(f"{'Element types':<25} {'Any':<15} {'Hashable only':<15}")
print("=" * 60)


# ============================================================================
# SECTION 7: EXERCISES
# ============================================================================

print("\n" + "=" * 60)
print("EXERCISES")
print("=" * 60 + "\n")

# -------------------------------------------------------
# Exercise 1: Remove Duplicates (Preserve Order)
# -------------------------------------------------------
# Given this list, remove duplicates while keeping the first occurrence order.
# Expected output: [4, 2, 7, 1, 9, 3, 5]

numbers_ex1 = [4, 2, 7, 1, 9, 3, 5, 4, 2, 7, 1, 3]

# Solution:
result_ex1 = list(dict.fromkeys(numbers_ex1))
print("Exercise 1 - Unique (ordered):", result_ex1)

print()

# -------------------------------------------------------
# Exercise 2: Common Elements Between Three Lists
# -------------------------------------------------------
# Find elements that appear in ALL three lists.
# Expected output: {3, 4}

list_a = [1, 2, 3, 4, 5]
list_b = [3, 4, 5, 6, 7]
list_c = [3, 4, 7, 8, 9]

# Solution:
common_all = set(list_a) & set(list_b) & set(list_c)
print("Exercise 2 - Common in all three:", common_all)

print()

# -------------------------------------------------------
# Exercise 3: Unique Characters in a String
# -------------------------------------------------------
# Count how many unique characters (excluding spaces) are in the sentence.
# Then print them in alphabetical order.

sentence = "the quick brown fox jumps over the lazy dog"

# Solution:
unique_chars = set(sentence.replace(" ", ""))
print("Exercise 3 - Unique character count:", len(unique_chars))
print("Exercise 3 - Unique chars (sorted):", sorted(unique_chars))
# Fun fact: this sentence is a pangram (contains all 26 letters!)
print("Is pangram?", len(unique_chars) == 26)

print()

# -------------------------------------------------------
# Exercise 4: Symmetric Difference Application
# -------------------------------------------------------
# Two teams submitted their project ideas. Find ideas that are
# unique to each team (not shared).

team_alpha_ideas = {
    "chatbot", "weather app", "todo list",
    "calculator", "game"
}
team_beta_ideas = {
    "blog", "weather app", "music player",
    "calculator", "portfolio"
}

# Solution:
unique_ideas = team_alpha_ideas ^ team_beta_ideas
shared_ideas = team_alpha_ideas & team_beta_ideas
only_alpha = team_alpha_ideas - team_beta_ideas
only_beta = team_beta_ideas - team_alpha_ideas

print("Exercise 4:")
print("  Shared ideas:", shared_ideas)
print("  Only Team Alpha:", only_alpha)
print("  Only Team Beta:", only_beta)
print("  All unique ideas:", unique_ideas)

print()

# -------------------------------------------------------
# Exercise 5: Permission Checker
# -------------------------------------------------------
# Build a simple permission checker. Given a user's permissions
# and the required permissions for different actions, determine
# which actions the user can and cannot perform.

user_perms = {"read", "write", "comment", "share"}

action_requirements = {
    "view_post": {"read"},
    "edit_post": {"read", "write"},
    "delete_post": {"read", "write", "admin"},
    "comment_post": {"read", "comment"},
    "share_post": {"read", "share"},
    "manage_users": {"admin", "superadmin"},
}

# Solution:
print("Exercise 5 - Permission Checker:")
print(f"User permissions: {user_perms}\n")

for action, required in action_requirements.items():
    can_do = required <= user_perms  # issubset
    status = "ALLOWED" if can_do else "DENIED"
    if not can_do:
        missing = required - user_perms
        print(f"  {action:<20} {status} (missing: {missing})")
    else:
        print(f"  {action:<20} {status}")

print()
print("=" * 60)
print("Congratulations! You've completed the Sets lesson!")
print("=" * 60)
