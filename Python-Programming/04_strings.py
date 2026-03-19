# We import these at the top (PEP 8 style) even though they're used later.
import itertools
from collections import Counter

# ============================================================================
#                          STRINGS IN PYTHON
# ============================================================================
# Strings are sequences of characters. They are IMMUTABLE -- once created,
# you cannot change individual characters. Any "modification" creates a
# new string.
#
# Strings can be created with:
#   - Single quotes:  'hello'
#   - Double quotes:  "hello"
#   - Triple quotes:  '''multi-line''' or """multi-line"""
#
# WHY DOES THIS MATTER?
# ---------------------
# Strings are one of the most used data types in programming. You'll
# work with strings in virtually every program:
#   - User input/output
#   - Reading and writing files
#   - Web development (HTML, URLs, JSON)
#   - Data cleaning and parsing
#   - Passwords, emails, names, addresses
#
# REAL-WORLD ANALOGY:
# Think of a string as a NECKLACE of beads. Each bead is one character.
#   - You can look at any bead by its position (indexing).
#   - You can look at a segment of beads (slicing).
#   - But you CANNOT change a bead in place (immutability).
#   - To "change" it, you must make a NEW necklace.
#
# IMMUTABILITY -- WHY?
# When you do s = "hello" and then s = "world", you're NOT changing the
# original string. You're creating a NEW string "world" and pointing the
# variable s to it. The old "hello" still exists in memory until Python
# cleans it up. This makes strings safe to use as dictionary keys and
# in sets (just like numbers).
# ============================================================================


# ────────────────────────────────────────────────────────────────────────────
# 1. STRING BASICS
# ────────────────────────────────────────────────────────────────────────────

print("=" * 60)
print("               1. STRING BASICS")
print("=" * 60)

# --- 1.1 Creating strings ---
# Single and double quotes are IDENTICAL in Python.
# Use whichever you prefer, but be consistent.
# TIP: Use double quotes when your string contains an apostrophe:
#      "it's" instead of 'it\'s'
s1 = 'Hello'
s2 = "World"

# Triple quotes allow multi-line strings. They preserve line breaks.
# Also used for docstrings (function documentation).
s3 = """This is a
multi-line string"""

print(s1)
print(s2)
print(s3)

# Empty string: a string with zero characters
empty = ""
print(f"Empty string: '{empty}', length: {len(empty)}")

# Single character strings are still strings (no 'char' type in Python)
single = "A"
print(f"Type of 'A': {type(single)}")  # <class 'str'>

# --- 1.2 String concatenation and repetition ---
# Concatenation: joining strings together with +
greeting = s1 + " " + s2 + "!"     # concatenation with +
print(f"Concatenation: {greeting}")

# Repetition: repeating a string N times with *
separator = "-" * 30                 # repetition with *
print(f"Repetition:    {separator}")

# COMMON MISTAKE: You cannot concatenate a string with a number directly.
# "Age: " + 25  ->  TypeError!
# Fix: convert the number to a string first.
age = 25
# BAD:  "Age: " + age  (TypeError)
# GOOD: "Age: " + str(age)
# BEST: f"Age: {age}"  (f-string, covered in section 4)
print("Age: " + str(age))

# Concatenating many strings: use join() instead of + in a loop.
# WHY? Using + in a loop creates a new string every iteration, which
# is slow for large numbers of strings. join() does it in one step.
words = ["Hello", "beautiful", "world"]
slow_way = ""
for w in words:
    slow_way += w + " "     # creates a new string each time!
fast_way = " ".join(words)  # does it all at once
print(f"Slow way: '{slow_way.strip()}'")
print(f"Fast way: '{fast_way}'")

# --- 1.3 String length ---
print(f"Length of '{greeting}': {len(greeting)}")
# len() counts ALL characters including spaces and punctuation.
print(f"Length of '  hi  ': {len('  hi  ')}")  # 6, spaces count!


# ────────────────────────────────────────────────────────────────────────────
# 2. INDEXING AND SLICING
# ────────────────────────────────────────────────────────────────────────────
# Strings are sequences, so indexing and slicing work like lists.
# IMPORTANT: Strings are immutable -- s[0] = "X" raises an error!
#
# REAL-WORLD ANALOGY:
# Think of a street with houses numbered 0, 1, 2, ...
#   - Indexing: "What's at house number 3?" -> s[3]
#   - Slicing:  "Give me houses 2 through 5" -> s[2:6]
#   - Negative index: "What's at the LAST house?" -> s[-1]
#     (Counting from the end: -1 is last, -2 is second-to-last, etc.)

print("\n" + "=" * 60)
print("            2. INDEXING AND SLICING")
print("=" * 60)

text = "Python Programming"
#       P y t h o n   P r o g  r  a  m  m  i  n  g
#       0 1 2 3 4 5 6 7 8 9 10 11 12 13 14 15 16 17
#      -18                                       -1

print(f"text = '{text}'")
print(f"text[0]    = '{text[0]}'")       # P  (first character)
print(f"text[-1]   = '{text[-1]}'")      # g  (last character)
print(f"text[0:6]  = '{text[0:6]}'")     # Python (chars 0-5)
print(f"text[7:]   = '{text[7:]}'")      # Programming (7 to end)
print(f"text[:6]   = '{text[:6]}'")      # Python (start to 5)
print(f"text[::2]  = '{text[::2]}'")     # Pto rgamn (every 2nd)
print(f"text[::-1] = '{text[::-1]}'")    # gnimmargorP nohtyP

# IMPORTANT: Slicing NEVER raises an IndexError, even with out-of-range
# indices. It just returns what it can:
print(f"text[0:100] = '{text[0:100]}'")  # no error, returns all
print(f"text[50:60] = '{text[50:60]}'")  # no error, returns ''

# But indexing DOES raise an IndexError:
# text[100]  ->  IndexError: string index out of range

# Slice notation: s[start:stop:step]
#   start: where to begin (inclusive, default 0)
#   stop:  where to end (EXCLUSIVE, default end of string)
#   step:  how many to skip (default 1)
#
# KEY INSIGHT: stop is EXCLUSIVE. s[0:3] gives characters 0, 1, 2.
# Think of it as: "stop BEFORE reaching index 3."
print(f"\ntext[2:8]   = '{text[2:8]}'")     # thon P
print(f"text[::3]   = '{text[::3]}'")       # Ph ga (every 3rd)
print(f"text[-6:]   = '{text[-6:]}'")        # mming (last 6)
print(f"text[:-6]   = '{text[:-6]}'")        # Python Progra

# Membership check
print(f"\n'Python' in text: {'Python' in text}")    # True
print(f"'java' in text:   {'java' in text}")        # False
# 'in' is case-sensitive! 'python' in text would be False.
print(f"'python' in text: {'python' in text}")      # False


# ────────────────────────────────────────────────────────────────────────────
# 3. STRING METHODS
# ────────────────────────────────────────────────────────────────────────────
# Strings have many built-in methods. They all return NEW strings
# (since strings are immutable).
#
# IMPORTANT: Methods are called with dot notation: string.method()
# The original string is NEVER modified.
# Example:
#   s = "hello"
#   s.upper()     # returns "HELLO" but does NOT change s
#   s is still "hello"!
#   To keep the result: s = s.upper()

print("\n" + "=" * 60)
print("              3. STRING METHODS")
print("=" * 60)

sample = "  Hello, World!  "

# --- 3.1 Case methods ---
print("--- Case Methods ---")
print(f"upper():      '{sample.upper()}'")
print(f"lower():      '{sample.lower()}'")
print(f"title():      '{'hello world'.title()}'")         # Hello World
print(f"capitalize(): '{'hello world'.capitalize()}'")     # Hello world
print(f"swapcase():   '{'Hello'.swapcase()}'")             # hELLO

# WHY? Case methods are essential for:
# - Case-insensitive comparison: name.lower() == "alice"
# - Display formatting: title() for headlines
# - Data normalization: converting all input to lowercase before storing

# --- 3.2 Whitespace methods ---
print("\n--- Whitespace Methods ---")
print(f"strip():      '{sample.strip()}'")       # removes both sides
print(f"lstrip():     '{sample.lstrip()}'")      # removes left
print(f"rstrip():     '{sample.rstrip()}'")      # removes right

# WHY? User input often has extra spaces:
# username = input("Enter name: ")  # user types "  Alice  "
# username.strip()  ->  "Alice"
#
# strip() also removes newlines (\n), tabs (\t), and other whitespace.
# You can strip specific characters too:
print(f"strip dots:   '{'...hello...'.strip('.')}'")  # hello
print(f"strip dashes: '{'---hello---'.strip('-')}'")  # hello

# --- 3.3 Search methods ---
print("\n--- Search Methods ---")
s = "Hello World Hello Python"
print(f"find('Hello'):   {s.find('Hello')}")       # 0  (first occurrence)
print(f"rfind('Hello'):  {s.rfind('Hello')}")      # 12 (last occurrence)
print(f"find('Java'):    {s.find('Java')}")        # -1 (not found)
print(f"count('Hello'):  {s.count('Hello')}")      # 2
print(f"startswith('Hello'): {s.startswith('Hello')}")  # True
print(f"endswith('Python'):  {s.endswith('Python')}")   # True
print(f"index('World'):  {s.index('World')}")      # 6

# COMMON MISTAKE: find() vs index()
# - find() returns -1 if not found (safe)
# - index() raises ValueError if not found (crashes!)
# Always use find() unless you WANT an error on not-found.
#
# Example:
#   s.find("Java")   ->  -1  (safe, no error)
#   s.index("Java")  ->  ValueError: substring not found

# --- 3.4 Replace ---
print("\n--- Replace ---")
original = "I love Java and Java is great"
modified = original.replace("Java", "Python")
print(f"Original: {original}")
print(f"Replaced: {modified}")

# Replace only first occurrence
modified2 = original.replace("Java", "Python", 1)
print(f"Replace 1: {modified2}")

# Replace can also be used to DELETE characters (replace with ""):
no_spaces = "Hello World".replace(" ", "")
print(f"Remove spaces: '{no_spaces}'")  # HelloWorld

# --- 3.5 Split and Join ---
# split() breaks a string into a list
# join() combines a list into a string
#
# These two are INVERSES of each other:
#   "a,b,c".split(",")  ->  ["a", "b", "c"]
#   ",".join(["a", "b", "c"])  ->  "a,b,c"
#
# WHY? Extremely common in data processing:
# - Parsing CSV files: "Alice,25,Istanbul".split(",")
# - Building file paths: "/".join(["home", "user", "docs"])
# - Processing user input word by word
print("\n--- Split and Join ---")

sentence = "Python is a great programming language"
words = sentence.split()          # splits by whitespace by default
print(f"split():      {words}")

csv_data = "apple,banana,cherry,date"
items = csv_data.split(",")       # split by comma
print(f"split(','):   {items}")

# split with a limit: split at most N times
limited = "a:b:c:d:e".split(":", 2)
print(f"split(':', 2): {limited}")    # ['a', 'b', 'c:d:e']

# splitlines: split by line breaks
multiline = "Line 1\nLine 2\nLine 3"
lines = multiline.splitlines()
print(f"splitlines(): {lines}")       # ['Line 1', 'Line 2', 'Line 3']

# join: string.join(list)
# The string you call .join() on is the SEPARATOR.
joined = " - ".join(items)
print(f"join(' - '):  {joined}")

path = "/".join(["home", "user", "documents"])
print(f"join('/'):    {path}")

# COMMON MISTAKE with join():
# join() only works with strings, not numbers!
# " ".join([1, 2, 3])  ->  TypeError!
# Fix: convert numbers to strings first:
numbers = [1, 2, 3]
print(f"join numbers: {', '.join(str(n) for n in numbers)}")

# --- 3.6 Checking string content ---
# These methods return True or False. Very useful for validation.
print("\n--- Checking Methods (return True/False) ---")
print(f"'hello'.isalpha():    {'hello'.isalpha()}")      # True (only letters)
print(f"'12345'.isdigit():    {'12345'.isdigit()}")      # True (only digits)
print(f"'hello123'.isalnum(): {'hello123'.isalnum()}")   # True (letters+digits)
print(f"'   '.isspace():      {'   '.isspace()}")        # True (only whitespace)
print(f"'HELLO'.isupper():    {'HELLO'.isupper()}")      # True
print(f"'hello'.islower():    {'hello'.islower()}")      # True

# COMMON GOTCHA: These return False for empty strings!
print(f"''.isalpha():         {''.isalpha()}")           # False
print(f"''.isdigit():         {''.isdigit()}")           # False

# WHY? Useful for input validation:
# user_input = input("Enter your age: ")
# if user_input.isdigit():
#     age = int(user_input)
# else:
#     print("Please enter a number!")

# Additional check methods:
print(f"'Title Case'.istitle(): {'Title Case'.istitle()}")  # True
print(f"'abc123'.isidentifier(): {'abc123'.isidentifier()}")  # True
# isidentifier() checks if a string is a valid Python variable name.


# ────────────────────────────────────────────────────────────────────────────
# 4. STRING FORMATTING
# ────────────────────────────────────────────────────────────────────────────
# There are 3 ways to format strings in Python.
# We'll cover all three, but f-strings are the RECOMMENDED approach.
#
# WHY? String formatting is how you build dynamic messages:
#   "Hello, Alice! You scored 95 points."
# Without formatting, you'd have to concatenate:
#   "Hello, " + name + "! You scored " + str(score) + " points."
# Formatting is cleaner, faster, and less error-prone.

print("\n" + "=" * 60)
print("            4. STRING FORMATTING")
print("=" * 60)

name = "Alice"
age = 25
gpa = 3.856

# --- 4.1 f-strings (recommended, Python 3.6+) ---
# f-strings are the BEST way to format strings. Use them.
# Put f before the quote, then put expressions inside {}.
print("--- f-strings ---")
print(f"Name: {name}, Age: {age}")

# Format specifiers go after a colon inside the braces:
print(f"GPA: {gpa:.2f}")                # 2 decimal places -> 3.86
print(f"{'Centered':^20}")              # centered in 20 chars
print(f"{'Left':<20}|")                 # left-aligned
print(f"{'Right':>20}")                 # right-aligned
print(f"Pi: {3.14159:.3f}")             # 3.142
print(f"Big number: {1000000:,}")       # 1,000,000
print(f"Percentage: {0.856:.1%}")       # 85.6%

# You can put ANY expression inside {}:
print(f"2 + 3 = {2 + 3}")
print(f"Name upper: {name.upper()}")
print(f"List: {[x**2 for x in range(5)]}")

# FORMAT SPEC MINI-REFERENCE:
#   {value:width}       -> minimum width
#   {value:<width}      -> left-align
#   {value:>width}      -> right-align
#   {value:^width}      -> center-align
#   {value:.Nf}         -> N decimal places (float)
#   {value:,}           -> thousands separator
#   {value:.N%}         -> percentage with N decimals
#   {value:0Nd}         -> zero-padded integer (e.g., 007)
print(f"Zero-padded: {42:05d}")          # 00042
print(f"Binary: {42:b}")                 # 101010
print(f"Hex: {255:x}")                   # ff
print(f"Oct: {8:o}")                     # 10

# --- 4.2 .format() method ---
# Older style, but still used in some codebases.
print("\n--- .format() method ---")
print("Name: {}, Age: {}".format(name, age))
print("Name: {0}, Age: {1}, Name again: {0}".format(name, age))
print("Name: {n}, Age: {a}".format(n=name, a=age))

# WHY LEARN THIS? You'll see it in older code, and it's useful when
# you need to reuse the format string:
template = "Dear {name}, your balance is ${balance:.2f}."
print(template.format(name="Alice", balance=1234.5))
print(template.format(name="Bob", balance=567.89))

# --- 4.3 %-formatting (old style, less recommended) ---
# C-style formatting. You'll see this in old Python code.
print("\n--- %-formatting ---")
print("Name: %s, Age: %d, GPA: %.2f" % (name, age, gpa))
# %s = string, %d = integer, %f = float, %.2f = float with 2 decimals
# NOTE: This style is NOT recommended for new code. Use f-strings.


# ────────────────────────────────────────────────────────────────────────────
# 5. ESCAPE CHARACTERS
# ────────────────────────────────────────────────────────────────────────────
# Sometimes you need special characters in strings that you can't
# type directly. Backslash (\) is the "escape" character.
#
# REAL-WORLD ANALOGY:
# It's like using codes in a telegram: "STOP" means period,
# "NEWPARA" means new paragraph. The escape character \ tells Python
# "the next character has a special meaning."

print("\n" + "=" * 60)
print("            5. ESCAPE CHARACTERS")
print("=" * 60)

# Common escape sequences:
# \n  -> newline (go to next line)
# \t  -> tab (horizontal indent)
# \\  -> literal backslash
# \'  -> single quote (inside single-quoted string)
# \"  -> double quote (inside double-quoted string)
# \0  -> null character
# \r  -> carriage return

print("Line 1\nLine 2")
print("Column1\tColumn2\tColumn3")
print("Path: C:\\Users\\Desktop")
print("She said \"Hello!\"")

# Raw strings: prefix with r to ignore escape characters.
# WHY? Very useful for:
# 1. Windows file paths: r"C:\Users\Desktop\new_folder"
# 2. Regular expressions: r"\d{3}-\d{4}"
# Without r, you'd need double backslashes everywhere.
print(r"Raw string: \n is not a newline")
print(r"Windows path: C:\Users\Desktop\file.txt")

# COMMON MISTAKE: Forgetting to escape backslashes
# print("C:\new_folder")  ->  C:  (then a newline)  ew_folder
# Fix: print("C:\\new_folder") or print(r"C:\new_folder")

# --- Unicode characters ---
# Python strings are Unicode by default, so you can use characters
# from any language:
print("\nUnicode examples:")
print("Turkish: Merhaba Dunya!")
print(f"Emoji via escape: {'\\u2764'} -> {chr(0x2764)}")
print(f"Greek pi: \\u03C0 -> {chr(0x03C0)}")


# ────────────────────────────────────────────────────────────────────────────
# 6. ITERATING OVER STRINGS
# ────────────────────────────────────────────────────────────────────────────
# Since strings are sequences, you can loop through them character
# by character, just like looping through a list.

print("\n" + "=" * 60)
print("          6. ITERATING OVER STRINGS")
print("=" * 60)

word = "Python"

# Character by character (most common)
print("Characters:", end=" ")
for ch in word:
    print(ch, end=" ")
print()

# With index using enumerate()
print("With index:")
for i, ch in enumerate(word):
    print(f"  [{i}] = '{ch}'")

# ALTERNATIVE: Using range(len(...)) -- less Pythonic but sometimes needed
print("With range:")
for i in range(len(word)):
    print(f"  [{i}] = '{word[i]}'")

# --- Practical iteration examples ---
print("\n--- Practical examples ---")

# Count uppercase vs lowercase letters
text_mixed = "Hello World"
upper_count = sum(1 for c in text_mixed if c.isupper())
lower_count = sum(1 for c in text_mixed if c.islower())
print(f"'{text_mixed}': {upper_count} upper, {lower_count} lower")

# Find all positions of a character
target_char = "l"
positions = [i for i, c in enumerate("hello world") if c == target_char]
print(f"Positions of '{target_char}' in 'hello world': {positions}")

# Build a new string by transforming each character
# Example: replace vowels with *
original_text = "Hello World"
censored_vowels = ""
for ch in original_text:
    if ch.lower() in "aeiou":
        censored_vowels += "*"
    else:
        censored_vowels += ch
print(f"Vowels censored: '{censored_vowels}'")

# ALTERNATIVE: Using a list comprehension + join (faster for long strings)
censored_v2 = "".join(
    "*" if ch.lower() in "aeiou" else ch
    for ch in original_text
)
print(f"Vowels censored (v2): '{censored_v2}'")


# ────────────────────────────────────────────────────────────────────────────
# 7. USEFUL STRING OPERATIONS
# ────────────────────────────────────────────────────────────────────────────

print("\n" + "=" * 60)
print("        7. USEFUL STRING OPERATIONS")
print("=" * 60)

# --- 7.1 Reverse a string ---
s = "Hello"
reversed_s = s[::-1]
print(f"Reversed '{s}': '{reversed_s}'")

# WHY [::-1]? The slice notation s[start:stop:step] with step=-1
# means "go backwards." Omitting start and stop means "from end to
# beginning." It's a Python idiom you'll see everywhere.

# ALTERNATIVE: Using reversed() + join
reversed_s2 = "".join(reversed(s))
print(f"Reversed (v2): '{reversed_s2}'")


# --- 7.2 Check palindrome ---
def is_palindrome(s):
    """Check if a string reads the same forwards and backwards."""
    s = s.lower().replace(" ", "")
    return s == s[::-1]


print(f"\n'racecar' is palindrome: {is_palindrome('racecar')}")
print(f"'hello' is palindrome:   {is_palindrome('hello')}")
print(f"'A man a plan a canal Panama': "
      f"{is_palindrome('A man a plan a canal Panama')}")


# --- 7.3 Character frequency ---
text = "mississippi"
freq = {}
for ch in text:
    freq[ch] = freq.get(ch, 0) + 1
    # .get(ch, 0) returns the current count for ch, or 0 if ch is new.
    # Then we add 1 to it.
print(f"\nFrequency of '{text}': {freq}")

# ALTERNATIVE: Using collections.Counter (one line!)
freq_counter = Counter(text)
print(f"Frequency (Counter): {dict(freq_counter)}")
# Counter also has useful methods:
print(f"Most common 2: {freq_counter.most_common(2)}")


# --- 7.4 ord() and chr() -- character <-> ASCII/Unicode value ---
# Every character has a numeric code. ord() gets the code, chr() gets
# the character from a code.
# WHY? Useful for:
# - Encryption/ciphers (shifting character codes)
# - Checking if characters are in a range
# - Converting between number systems
print(f"\nord('A') = {ord('A')}")    # 65
print(f"ord('a') = {ord('a')}")      # 97
print(f"chr(65)  = {chr(65)}")       # A
print(f"chr(97)  = {chr(97)}")       # a

# The difference between 'a' and 'A' is always 32:
print(f"ord('a') - ord('A') = {ord('a') - ord('A')}")  # 32

# Print the entire alphabet using chr():
alphabet = "".join(chr(i) for i in range(ord('a'), ord('z') + 1))
print(f"Alphabet: {alphabet}")


# --- 7.5 String multiplication and padding ---
print("\n--- Padding methods ---")
s = "42"
print(f"zfill(5):  '{s.zfill(5)}'")        # '00042' (zero-pad)
ljust_result = s.ljust(10, ".")
rjust_result = s.rjust(10, ".")
center_result = s.center(10, ".")
print(f"ljust(10): '{ljust_result}'")      # '42........'
print(f"rjust(10): '{rjust_result}'")      # '........42'
print(f"center(10):'{center_result}'")     # '....42....'

# WHY? Useful for formatting output, building simple tables,
# or padding numbers (like file names: image_001, image_002, ...).


# --- 7.6 Checking and cleaning strings ---
print("\n--- Common cleaning patterns ---")
# Remove extra whitespace (multiple spaces -> single space)
messy = "  Hello    World   How   Are   You  "
clean = " ".join(messy.split())
print(f"Cleaned: '{clean}'")
# How it works: split() without args splits on ANY whitespace and
# removes empty strings. join() puts them back with single spaces.

# Remove specific characters
dirty = "###Hello###World###"
clean = dirty.strip("#")
print(f"Stripped #: '{clean}'")

# Keep only letters and spaces
mixed = "H3ll0 W0rld! 123"
letters_only = "".join(c for c in mixed if c.isalpha() or c == " ")
print(f"Letters only: '{letters_only}'")


# ============================================================================
#                           EXERCISES
# ============================================================================

# ╔═══════════════════════════════════════════════════════════════════════════╗
# ║ EXERCISE 1 - Word Counter                                              ║
# ║                                                                         ║
# ║ Given a sentence, count:                                                ║
# ║ a) Total number of words                                                ║
# ║ b) Total number of characters (excluding spaces)                        ║
# ║ c) Number of vowels and consonants                                      ║
# ║ d) The longest word                                                     ║
# ║                                                                         ║
# ║ Test: "The quick brown fox jumps over the lazy dog"                     ║
# ╚═══════════════════════════════════════════════════════════════════════════╝

print("\n" + "=" * 60)
print("EXERCISE 1 SOLUTION - Word Counter")
print("=" * 60)

sentence = "The quick brown fox jumps over the lazy dog"
words = sentence.split()

# a) Word count
print(f"Words: {len(words)}")

# b) Characters (no spaces)
# We sum the length of each word (which excludes the spaces between them).
chars = sum(len(w) for w in words)
print(f"Characters (no spaces): {chars}")
# ALTERNATIVE: remove all spaces and take the length
chars_alt = len(sentence.replace(" ", ""))
print(f"Characters (alt method): {chars_alt}")

# c) Vowels and consonants
# First, lowercase everything and remove spaces.
lower = sentence.lower().replace(" ", "")
vowels = sum(1 for c in lower if c in "aeiou")
consonants = sum(1 for c in lower if c.isalpha() and c not in "aeiou")
print(f"Vowels: {vowels}, Consonants: {consonants}")

# d) Longest word
# max() with key=len finds the string with the most characters.
longest = max(words, key=len)
print(f"Longest word: '{longest}' ({len(longest)} chars)")

# BONUS: Find the shortest word
shortest = min(words, key=len)
print(f"Shortest word: '{shortest}' ({len(shortest)} chars)")

# BONUS: Word frequency
word_freq = Counter(sentence.lower().split())
print(f"Word frequency: {dict(word_freq)}")


# ╔═══════════════════════════════════════════════════════════════════════════╗
# ║ EXERCISE 2 - Caesar Cipher                                             ║
# ║                                                                         ║
# ║ Write two functions:                                                    ║
# ║   encrypt(text, shift) -> shift each letter forward by 'shift'         ║
# ║   decrypt(text, shift) -> shift each letter backward by 'shift'        ║
# ║                                                                         ║
# ║ Only shift letters (a-z, A-Z). Leave other characters unchanged.       ║
# ║ Wrap around: 'z' shifted by 1 becomes 'a'.                             ║
# ║                                                                         ║
# ║ Test: encrypt("Hello, World!", 3) -> "Khoor, Zruog!"                   ║
# ╚═══════════════════════════════════════════════════════════════════════════╝

print("\n" + "=" * 60)
print("EXERCISE 2 SOLUTION - Caesar Cipher")
print("=" * 60)

# HOW IT WORKS:
# The Caesar cipher shifts each letter by a fixed number of positions.
# With shift=3: A->D, B->E, ..., X->A, Y->B, Z->C
#
# The math:
#   1. Get the character's position (0-25) by subtracting the base ('A'=65)
#   2. Add the shift
#   3. Use % 26 to wrap around (so 27 becomes 1, meaning 'B')
#   4. Add the base back to get the final character code


def encrypt(text, shift):
    """Encrypt text using Caesar cipher with the given shift."""
    result = ""
    for ch in text:
        if ch.isalpha():
            # Determine the base: 'A' for uppercase, 'a' for lowercase
            base = ord('A') if ch.isupper() else ord('a')
            # Shift the character and wrap around using modulo 26
            shifted = (ord(ch) - base + shift) % 26 + base
            result += chr(shifted)
        else:
            # Non-letter characters (spaces, punctuation) stay the same
            result += ch
    return result


def decrypt(text, shift):
    """Decrypt by shifting in the opposite direction."""
    return encrypt(text, -shift)


original = "Hello, World!"
encrypted = encrypt(original, 3)
decrypted = decrypt(encrypted, 3)
print(f"Original:  {original}")
print(f"Encrypted: {encrypted}")
print(f"Decrypted: {decrypted}")

# Extra test: shift by 13 is called ROT13 (encrypt == decrypt!)
rot13 = encrypt("Hello", 13)
print(f"ROT13 encrypt: {rot13}")
print(f"ROT13 decrypt: {encrypt(rot13, 13)}")


# ╔═══════════════════════════════════════════════════════════════════════════╗
# ║ EXERCISE 3 - String Compression                                        ║
# ║                                                                         ║
# ║ Write a function compress(s) that performs basic string compression      ║
# ║ using counts of repeated characters.                                    ║
# ║                                                                         ║
# ║ "aabcccccaaa" -> "a2b1c5a3"                                            ║
# ║ "abcdef"      -> "abcdef" (return original if compressed not shorter)   ║
# ╚═══════════════════════════════════════════════════════════════════════════╝

print("\n" + "=" * 60)
print("EXERCISE 3 SOLUTION - String Compression")
print("=" * 60)

# HOW IT WORKS:
# Walk through the string character by character.
# Count consecutive identical characters.
# When the character changes, write the previous character + its count.
# At the end, if the compressed string isn't shorter, return the original.


def compress(s):
    """Compress a string by replacing runs of characters with counts."""
    if not s:
        return s

    compressed = ""
    count = 1

    for i in range(1, len(s)):
        if s[i] == s[i - 1]:
            # Same character as before, keep counting
            count += 1
        else:
            # Different character: write the previous group
            compressed += s[i - 1] + str(count)
            count = 1   # reset count for new character

    # Don't forget the last group!
    compressed += s[-1] + str(count)

    # Only return compressed if it's actually shorter
    return compressed if len(compressed) < len(s) else s


test_cases = ["aabcccccaaa", "abcdef", "aaabbb", "aaaaaa"]
for tc in test_cases:
    print(f"  '{tc}' -> '{compress(tc)}'")


# ALTERNATIVE: Using itertools.groupby (advanced)


def compress_groupby(s):
    """Same as compress, using itertools.groupby."""
    if not s:
        return s
    compressed = "".join(
        f"{char}{sum(1 for _ in group)}"
        for char, group in itertools.groupby(s)
    )
    return compressed if len(compressed) < len(s) else s


print("Using groupby:")
for tc in test_cases:
    print(f"  '{tc}' -> '{compress_groupby(tc)}'")


# ╔═══════════════════════════════════════════════════════════════════════════╗
# ║ EXERCISE 4 - Email Validator (Simple)                                   ║
# ║                                                                         ║
# ║ Write a function is_valid_email(email) that checks:                     ║
# ║ - Contains exactly one '@'                                              ║
# ║ - Has at least one character before '@'                                 ║
# ║ - Has at least one '.' after '@'                                        ║
# ║ - Has at least one character after the last '.'                         ║
# ║ - No spaces anywhere                                                    ║
# ║                                                                         ║
# ║ Test: "user@mail.com" -> True, "invalid" -> False                      ║
# ╚═══════════════════════════════════════════════════════════════════════════╝

print("\n" + "=" * 60)
print("EXERCISE 4 SOLUTION - Email Validator")
print("=" * 60)

# NOTE: This is a SIMPLIFIED validator for learning purposes.
# Real email validation is much more complex (RFC 5322 defines the
# full rules). In production, use a library or regex pattern.


def is_valid_email(email):
    """
    Simple email validation.
    Checks basic structure: local@domain.tld
    """
    # Rule 1: No spaces
    if " " in email:
        return False
    # Rule 2: Exactly one @ sign
    if email.count("@") != 1:
        return False
    # Split into local part and domain
    local, domain = email.split("@")
    # Rule 3: Local part is not empty
    if len(local) == 0:
        return False
    # Rule 4: Domain has at least one dot
    if "." not in domain:
        return False
    # Rule 5: Domain doesn't end with a dot
    if domain.endswith("."):
        return False
    return True


emails = [
    "user@mail.com",
    "invalid",
    "a@b",
    "a@b.c",
    "@no.com",
    "no@.",
    "has space@mail.com",
]
for email in emails:
    status = "VALID" if is_valid_email(email) else "INVALID"
    print(f"  '{email}' -> {status}")


# ╔═══════════════════════════════════════════════════════════════════════════╗
# ║ EXERCISE 5 - Title Case Converter                                      ║
# ║                                                                         ║
# ║ Write a function custom_title(s) that converts a string to title case   ║
# ║ BUT keeps certain words lowercase (unless they are the first word):     ║
# ║   "the", "a", "an", "and", "or", "but", "in", "on", "at", "to", "of" ║
# ║                                                                         ║
# ║ Test: "the lord of the rings" -> "The Lord of the Rings"               ║
# ╚═══════════════════════════════════════════════════════════════════════════╝

print("\n" + "=" * 60)
print("EXERCISE 5 SOLUTION - Title Case Converter")
print("=" * 60)

# WHY NOT JUST USE .title()?
# Python's built-in .title() capitalizes EVERY word:
# "the lord of the rings".title() -> "The Lord Of The Rings"
# But in proper English titles, small words like "of", "the", "and"
# should stay lowercase (unless they're the first word).


def custom_title(s):
    """
    Convert to title case, keeping small words lowercase
    unless they are the first word.
    """
    small_words = {
        "the", "a", "an", "and", "or", "but",
        "in", "on", "at", "to", "of"
    }
    words = s.lower().split()
    result = []
    for i, word in enumerate(words):
        if i == 0 or word not in small_words:
            # First word is ALWAYS capitalized.
            # Words not in small_words are also capitalized.
            result.append(word.capitalize())
        else:
            result.append(word)
    return " ".join(result)


tests = [
    "the lord of the rings",
    "a tale of two cities",
    "the quick brown fox and the lazy dog",
]
for t in tests:
    print(f"  '{t}'")
    print(f"  -> '{custom_title(t)}'")
    print()
