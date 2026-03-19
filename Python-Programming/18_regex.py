"""
18_regex.py - Regular Expressions in Python
=============================================

Regular expressions (regex) are powerful pattern-matching tools for
searching, validating, extracting, and replacing text.  Think of
regex as "Ctrl+F on steroids" — instead of searching for an exact
word, you describe a PATTERN and the engine finds everything that
matches.

Topics covered:
    1. What are Regular Expressions?
    2. Basic Patterns
    3. Quantifiers
    4. Groups and Alternation
    5. Assertions (Lookahead / Lookbehind)
    6. Flags
    7. Common Patterns Library
    8. Practical Applications

Author : Learning Python Series
Date   : 2026-03-19
"""

# ============================================================
# IMPORTS
# ============================================================
import re


# ============================================================
# SECTION 1: WHAT ARE REGULAR EXPRESSIONS?
# ============================================================
# Real-world analogy:
#   Imagine you have a huge phone book and you want to find every
#   phone number that starts with "555".  You could read every
#   line, or you could describe a PATTERN:
#     "three digits 555, then a dash, then four more digits"
#   That pattern IS a regular expression.
#
# Why regex matters:
#   - Validation: "Is this a valid email address?"
#   - Parsing: "Extract all dates from this log file."
#   - Search/Replace: "Change every 'colour' to 'color'."
#   - Data extraction: "Pull all prices from this HTML page."
# ============================================================

print("=" * 70)
print("SECTION 1: WHAT ARE REGULAR EXPRESSIONS?")
print("=" * 70)

# ------------------------------------------------------------------
# 1.1  The re module
# ------------------------------------------------------------------
# Python's regex engine lives in the 're' module.
# Key functions:
#   re.search(pattern, string)   -> find FIRST match anywhere
#   re.match(pattern, string)    -> match only at the BEGINNING
#   re.findall(pattern, string)  -> list of ALL matches
#   re.finditer(pattern, string) -> iterator of Match objects
#   re.sub(pattern, repl, string)-> search and REPLACE
#   re.split(pattern, string)    -> split string by pattern

print("\n--- 1.1 Core re functions ---")

text = "My phone number is 555-1234 and my office is 555-5678."

# re.search — find the FIRST match
match = re.search(r"\d{3}-\d{4}", text)
if match:
    print("search found:", match.group())   # 555-1234

# re.match — matches only at the START of the string
match = re.match(r"My", text)
print("match 'My':", match.group() if match else "No match")

match = re.match(r"phone", text)
print("match 'phone':", match.group() if match else "No match")
# No match — "phone" is not at position 0

# re.findall — find ALL matches, returns list of strings
all_phones = re.findall(r"\d{3}-\d{4}", text)
print("findall:", all_phones)   # ['555-1234', '555-5678']

# re.finditer — like findall but returns Match objects
print("finditer:")
for m in re.finditer(r"\d{3}-\d{4}", text):
    print(f"  Found {m.group()} at position {m.start()}-{m.end()}")

# re.sub — search and replace
new_text = re.sub(r"\d{3}-\d{4}", "XXX-XXXX", text)
print("sub:", new_text)

# re.split — split by pattern
parts = re.split(r"\s+", "hello   world   python")
print("split:", parts)  # ['hello', 'world', 'python']

# ------------------------------------------------------------------
# 1.2  Match objects
# ------------------------------------------------------------------
# When re.search or re.match finds something, it returns a
# Match object with useful methods:
#   .group()   -> the matched text
#   .start()   -> start index of the match
#   .end()     -> end index (exclusive)
#   .span()    -> tuple (start, end)
#   .groups()  -> tuple of all captured groups

print("\n--- 1.2 Match objects ---")

m = re.search(r"(\d{3})-(\d{4})", text)
if m:
    print("Full match:", m.group())     # 555-1234
    print("Group 1:", m.group(1))       # 555
    print("Group 2:", m.group(2))       # 1234
    print("All groups:", m.groups())    # ('555', '1234')
    print("Start:", m.start())          # 19
    print("End:", m.end())              # 27
    print("Span:", m.span())            # (19, 27)

# ------------------------------------------------------------------
# 1.3  Raw strings r"..."
# ------------------------------------------------------------------
# In Python strings, backslash has special meaning:
#   "\n" = newline, "\t" = tab, "\d" = ... nothing special, but
#   Python still processes the backslash.
#
# In regex, \d means "any digit", \s means "whitespace", etc.
# To avoid conflicts, ALWAYS use raw strings: r"\d" tells Python
# "don't interpret this backslash — pass it literally to regex."
#
# Think of r"..." as "regex-safe strings."

print("\n--- 1.3 Raw strings ---")
print("Without raw string: '\\d' =", "\\d")  # escaped backslash-d
print("With raw string: r'\\d' =", r"\d")   # literally \d

# Example where it matters:
# We want to match a literal backslash followed by 'n':
test = r"line1\nline2"   # a string containing literal \n
m = re.search(r"\\n", test)
if m:
    print("Found literal backslash-n:", m.group())


# ============================================================
# SECTION 2: BASIC PATTERNS
# ============================================================
print("\n" + "=" * 70)
print("SECTION 2: BASIC PATTERNS")
print("=" * 70)

# ------------------------------------------------------------------
# 2.1  Literal characters
# ------------------------------------------------------------------
# The simplest regex: literal text matches itself.
#   Pattern "hello" matches the substring "hello".

print("\n--- 2.1 Literal characters ---")

result = re.findall(r"cat", "The cat sat on the catalog.")
print("Literal 'cat':", result)   # ['cat', 'cat']
# Note: it found 'cat' inside 'catalog' too!

# ------------------------------------------------------------------
# 2.2  The dot (.) — any character except newline
# ------------------------------------------------------------------
# The dot matches ANY single character except a newline (\n).
# Think of it as a wildcard card in a card game.

print("\n--- 2.2 The dot (.) ---")

result = re.findall(r"c.t", "cat cot cut c9t c\nt")
print("c.t matches:", result)  # ['cat', 'cot', 'cut', 'c9t']
# c\nt is NOT matched because . does not match \n (by default)

# ------------------------------------------------------------------
# 2.3  Anchors: ^ and $
# ------------------------------------------------------------------
# ^  = start of the string (or start of line with re.MULTILINE)
# $  = end of the string (or end of line with re.MULTILINE)
#
# Think of ^ as "the string must BEGIN with..." and $ as
# "the string must END with..."

print("\n--- 2.3 Anchors ^ and $ ---")

print(re.search(r"^Hello", "Hello World"))   # Match
print(re.search(r"^Hello", "Say Hello"))     # None
print(re.search(r"World$", "Hello World"))   # Match
print(re.search(r"World$", "World Cup"))     # None

# Full string match: use both ^ and $
m = re.search(r"^\d{5}$", "90210")
print("Is '90210' a 5-digit zip?", bool(m))  # True
m = re.search(r"^\d{5}$", "9021")
print("Is '9021' a 5-digit zip?", bool(m))   # False

# ------------------------------------------------------------------
# 2.4  Character classes: [...]
# ------------------------------------------------------------------
# [abc]   -> matches 'a', 'b', or 'c' (any ONE character)
# [a-z]   -> any lowercase letter
# [A-Z]   -> any uppercase letter
# [0-9]   -> any digit (same as \d)
# [a-zA-Z]-> any letter
# [^abc]  -> any character EXCEPT 'a', 'b', 'c' (negation)

print("\n--- 2.4 Character classes ---")

result = re.findall(r"[aeiou]", "Hello World")
print("Vowels:", result)  # ['e', 'o', 'o']

result = re.findall(r"[0-9]", "Room 404 is on floor 4")
print("Digits:", result)  # ['4', '0', '4', '4']

result = re.findall(r"[^aeiou ]", "Hello World")
print("Non-vowels/spaces:", result)  # ['H', 'l', 'l', 'W', 'r', 'l', 'd']

# ------------------------------------------------------------------
# 2.5  Predefined character classes
# ------------------------------------------------------------------
# \d  = [0-9]           digit
# \D  = [^0-9]          non-digit
# \w  = [a-zA-Z0-9_]    word character (letters, digits, underscore)
# \W  = [^a-zA-Z0-9_]   non-word character
# \s  = [ \t\n\r\f\v]   whitespace
# \S  = [^ \t\n\r\f\v]  non-whitespace

print("\n--- 2.5 Predefined classes ---")

text = "Order #12345 placed on 2026-03-19 at 10:30 AM"

print("Digits:", re.findall(r"\d", text)[:10], "...")
print("Words:", re.findall(r"\w+", text))
print("Non-word chars:", re.findall(r"\W+", text))

# ------------------------------------------------------------------
# 2.6  Escaping special characters
# ------------------------------------------------------------------
# These characters have special meaning in regex:
#   . ^ $ * + ? { } [ ] \ | ( )
# To match them literally, escape with a backslash: \. \* \+ etc.

print("\n--- 2.6 Escaping special characters ---")

# Find literal dots in a sentence
text = "Visit python.org or docs.python.org for help."
result = re.findall(r"\w+\.\w+", text)
print("Domains:", result)  # ['python.org', 'python.org']

# Find a literal dollar sign followed by digits
text = "The price is $42.99 and $100.00"
result = re.findall(r"\$\d+\.\d{2}", text)
print("Prices:", result)  # ['$42.99', '$100.00']


# ============================================================
# SECTION 3: QUANTIFIERS
# ============================================================
print("\n" + "=" * 70)
print("SECTION 3: QUANTIFIERS")
print("=" * 70)

# Quantifiers control HOW MANY times a pattern element repeats.
#   *     -> 0 or more (zero is okay!)
#   +     -> 1 or more (at least one)
#   ?     -> 0 or 1 (optional)
#   {n}   -> exactly n times
#   {n,m} -> between n and m times (inclusive)
#   {n,}  -> n or more times

# ------------------------------------------------------------------
# 3.1  * + ? quantifiers
# ------------------------------------------------------------------
print("\n--- 3.1 Basic quantifiers * + ? ---")

# * -> zero or more
result = re.findall(r"go*gle", "ggle gogle google gooogle")
print("go*gle:", result)   # ['ggle', 'gogle', 'google', 'gooogle']

# + -> one or more
result = re.findall(r"go+gle", "ggle gogle google gooogle")
print("go+gle:", result)   # ['gogle', 'google', 'gooogle']
# 'ggle' is excluded because + requires at least one 'o'

# ? -> zero or one (makes something optional)
result = re.findall(r"colou?r", "color colour colouur")
print("colou?r:", result)  # ['color', 'colour']
# The 'u' is optional (0 or 1 times)

# ------------------------------------------------------------------
# 3.2  {n}, {n,m}, {n,} quantifiers
# ------------------------------------------------------------------
print("\n--- 3.2 Curly brace quantifiers ---")

# {n} -> exactly n
result = re.findall(r"\d{3}", "12 123 1234 12345")
print(r"\d{3}:", result)  # ['123', '123', '123']

# {n,m} -> between n and m
result = re.findall(r"\d{2,4}", "1 12 123 1234 12345")
print(r"\d{2,4}:", result)  # ['12', '123', '1234', '1234']

# {n,} -> n or more
result = re.findall(r"\d{3,}", "1 12 123 1234 12345")
print(r"\d{3,}:", result)  # ['123', '1234', '12345']

# ------------------------------------------------------------------
# 3.3  Greedy vs Lazy matching
# ------------------------------------------------------------------
# By default, quantifiers are GREEDY: they match as MUCH as possible.
# Add ? after a quantifier to make it LAZY: match as LITTLE as
# possible.
#
# This matters a LOT with patterns like .*
#
# Real-world analogy: greedy is like a buffet lover who takes
# everything; lazy is like someone who takes just enough.

print("\n--- 3.3 Greedy vs Lazy ---")

html = "<b>bold</b> and <i>italic</i>"

# Greedy: .* matches as much as possible
greedy = re.findall(r"<.*>", html)
print("Greedy <.*>:", greedy)
# ['<b>bold</b> and <i>italic</i>']  -- matched EVERYTHING!

# Lazy: .*? matches as little as possible
lazy = re.findall(r"<.*?>", html)
print("Lazy <.*?>:", lazy)
# ['<b>', '</b>', '<i>', '</i>']  -- matched each tag separately

# Another example: extracting quoted strings
text = 'She said "hello" and "goodbye"'
greedy = re.findall(r'".*"', text)
print("Greedy quotes:", greedy)    # ['"hello" and "goodbye"']
lazy = re.findall(r'".*?"', text)
print("Lazy quotes:", lazy)        # ['"hello"', '"goodbye"']

# ------------------------------------------------------------------
# 3.4  Practical: Matching phone numbers
# ------------------------------------------------------------------
print("\n--- 3.4 Matching phone numbers ---")

text = """
Contact us at 555-123-4567 or (555) 123-4567.
International: +1-555-123-4567
Short: 123-4567
"""

# Pattern: optional country code, optional area code, number
pattern = r"\+?\d{0,2}-?\(?\d{3}\)?[-.\s]?\d{3}[-.\s]?\d{4}"
phones = re.findall(pattern, text)
print("Phone numbers found:")
for p in phones:
    print(f"  {p}")

# ------------------------------------------------------------------
# 3.5  Practical: Simple email matching
# ------------------------------------------------------------------
print("\n--- 3.5 Simple email matching ---")

text = """
Send to alice@example.com or bob.smith@company.co.uk
Invalid: @no-user.com and noat.sign.com
"""

# Simplified email pattern (not RFC-perfect, but practical)
pattern = r"[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}"
emails = re.findall(pattern, text)
print("Emails found:", emails)
# ['alice@example.com', 'bob.smith@company.co.uk']


# ============================================================
# SECTION 4: GROUPS AND ALTERNATION
# ============================================================
print("\n" + "=" * 70)
print("SECTION 4: GROUPS AND ALTERNATION")
print("=" * 70)

# ------------------------------------------------------------------
# 4.1  Capturing groups: (...)
# ------------------------------------------------------------------
# Parentheses create groups.  Each group captures its match,
# accessible via .group(1), .group(2), etc.
# Think of groups as labeled boxes that store parts of the match.

print("\n--- 4.1 Capturing groups ---")

text = "Date: 2026-03-19"
m = re.search(r"(\d{4})-(\d{2})-(\d{2})", text)
if m:
    print("Full match:", m.group())     # 2026-03-19
    print("Year:", m.group(1))          # 2026
    print("Month:", m.group(2))         # 03
    print("Day:", m.group(3))           # 19
    print("All groups:", m.groups())    # ('2026', '03', '19')

# findall with groups returns tuples
dates = "Events on 2026-03-19 and 2026-12-25"
result = re.findall(r"(\d{4})-(\d{2})-(\d{2})", dates)
print("Date tuples:", result)
# [('2026', '03', '19'), ('2026', '12', '25')]

# ------------------------------------------------------------------
# 4.2  Alternation: |
# ------------------------------------------------------------------
# The pipe | means OR: match this OR that.
# Think of it like a fork in the road.

print("\n--- 4.2 Alternation | ---")

text = "I have a cat and a dog and a parrot"
result = re.findall(r"cat|dog|parrot", text)
print("Pets:", result)  # ['cat', 'dog', 'parrot']

# Alternation with groups
text = "Error 404: Not Found. Error 500: Internal Server Error."
result = re.findall(r"Error (404|500)", text)
print("Error codes:", result)  # ['404', '500']

# ------------------------------------------------------------------
# 4.3  Non-capturing groups: (?:...)
# ------------------------------------------------------------------
# Sometimes you need parentheses for grouping but do NOT want
# to capture.  Use (?:...) — it groups without capturing.

print("\n--- 4.3 Non-capturing groups ---")

# We want to match 'http' or 'https' followed by ://
text = "Visit http://example.com or https://secure.com"
result = re.findall(r"(?:https?://)\S+", text)
print("URLs:", result)
# ['http://example.com', 'https://secure.com']

# Compare with capturing group:
result_capture = re.findall(r"(https?://)\S+", text)
print("With capturing:", result_capture)
# ['http://', 'https://']  -- findall returns the captured group!

# ------------------------------------------------------------------
# 4.4  Named groups: (?P<name>...)
# ------------------------------------------------------------------
# Named groups let you access matches by NAME instead of number.
# This makes code more readable and maintainable.

print("\n--- 4.4 Named groups ---")

text = "John Smith, age 30, email: john@example.com"
pattern = (
    r"(?P<name>[A-Z][a-z]+ [A-Z][a-z]+), "
    r"age (?P<age>\d+), "
    r"email: (?P<email>\S+)"
)
m = re.search(pattern, text)
if m:
    print("Name:", m.group("name"))     # John Smith
    print("Age:", m.group("age"))       # 30
    print("Email:", m.group("email"))   # john@example.com
    print("As dict:", m.groupdict())

# ------------------------------------------------------------------
# 4.5  Backreferences: \1, \2
# ------------------------------------------------------------------
# A backreference matches the SAME TEXT that was captured by a
# previous group.  \1 refers to group 1, \2 to group 2, etc.
#
# Use case: finding repeated words ("the the") or matching
# paired HTML tags.

print("\n--- 4.5 Backreferences ---")

# Find doubled words like "the the"
text = "This is is a test test of of regex"
result = re.findall(r"\b(\w+)\s+\1\b", text)
print("Doubled words:", result)  # ['is', 'test', 'of']

# Match simple paired HTML tags
html = "<b>bold</b> <i>italic</i> <b>broken</i>"
result = re.findall(r"<(\w+)>(.*?)</\1>", html)
print("Matched pairs:", result)
# [('b', 'bold'), ('i', 'italic')]  -- broken pair excluded

# ------------------------------------------------------------------
# 4.6  Practical: Parsing dates
# ------------------------------------------------------------------
print("\n--- 4.6 Parsing dates ---")

text = """
Meeting on 19/03/2026 and deadline 25-12-2026.
US format: 03/19/2026
ISO: 2026-03-19
"""

# Match DD/MM/YYYY or DD-MM-YYYY
pattern = r"(?P<day>\d{2})[/-](?P<month>\d{2})[/-](?P<year>\d{4})"
for m in re.finditer(pattern, text):
    print(f"  Date: {m.group()} -> "
          f"day={m.group('day')}, month={m.group('month')}, "
          f"year={m.group('year')}")

# ------------------------------------------------------------------
# 4.7  Practical: Extracting parts of URLs
# ------------------------------------------------------------------
print("\n--- 4.7 Extracting URL parts ---")

url = "https://www.example.com:8080/path/to/page?query=python&page=1"
pattern = (
    r"(?P<protocol>https?)://"
    r"(?P<domain>[^/:]+)"
    r"(?::(?P<port>\d+))?"
    r"(?P<path>/[^?]*)?"
    r"(?:\?(?P<query>.*))?"
)
m = re.search(pattern, url)
if m:
    print("Protocol:", m.group("protocol"))  # https
    print("Domain:", m.group("domain"))      # www.example.com
    print("Port:", m.group("port"))          # 8080
    print("Path:", m.group("path"))          # /path/to/page
    print("Query:", m.group("query"))        # query=python&page=1


# ============================================================
# SECTION 5: ASSERTIONS (LOOKAHEAD / LOOKBEHIND)
# ============================================================
# Assertions check that something IS or IS NOT around the match,
# but they do not CONSUME characters (zero-width).
#
# Think of them as "peeking" — you look ahead or behind without
# actually moving your position in the text.
# ============================================================

print("\n" + "=" * 70)
print("SECTION 5: ASSERTIONS (LOOKAHEAD / LOOKBEHIND)")
print("=" * 70)

# ------------------------------------------------------------------
# 5.1  Positive lookahead: (?=...)
# ------------------------------------------------------------------
# "Match X only if it is FOLLOWED BY Y"
# The Y is checked but not included in the match.

print("\n--- 5.1 Positive lookahead (?=...) ---")

# Find 'Python' only if followed by a version number
text = "Python 3.12 is great. Python is fun. Python 2.7 is old."
result = re.findall(r"Python(?= \d)", text)
print("Python followed by digit:", result)  # ['Python', 'Python']

# Find amounts followed by 'USD'
text = "Prices: 100 USD, 200 EUR, 50 USD"
result = re.findall(r"\d+(?= USD)", text)
print("Amounts in USD:", result)  # ['100', '50']

# ------------------------------------------------------------------
# 5.2  Negative lookahead: (?!...)
# ------------------------------------------------------------------
# "Match X only if it is NOT followed by Y"

print("\n--- 5.2 Negative lookahead (?!...) ---")

# Find 'Python' NOT followed by a digit (no version number)
text = "Python 3.12 is great. Python is fun. Python 2.7 is old."
result = re.findall(r"Python(?! \d)", text)
print("Python without version:", result)  # ['Python']

# Find numbers NOT followed by '%'
text = "Score: 85%, Value: 42, Rate: 99%"
result = re.findall(r"\d+(?!%)", text)
print("Numbers not percentages:", result)
# Note: may include partial matches — use word boundaries

# ------------------------------------------------------------------
# 5.3  Positive lookbehind: (?<=...)
# ------------------------------------------------------------------
# "Match X only if it is PRECEDED BY Y"
# Note: lookbehinds in Python must be fixed-width (no * or +).

print("\n--- 5.3 Positive lookbehind (?<=...) ---")

# Find numbers that come after a dollar sign
text = "Costs: $100, $250, 300, $50"
result = re.findall(r"(?<=\$)\d+", text)
print("Dollar amounts:", result)  # ['100', '250', '50']

# Extract values after "name: "
text = "name: Alice, age: 30, name: Bob, age: 25"
result = re.findall(r"(?<=name: )\w+", text)
print("Names:", result)  # ['Alice', 'Bob']

# ------------------------------------------------------------------
# 5.4  Negative lookbehind: (?<!...)
# ------------------------------------------------------------------
# "Match X only if it is NOT preceded by Y"

print("\n--- 5.4 Negative lookbehind (?<!...) ---")

# Find numbers NOT preceded by a dollar sign
text = "Costs: $100, $250, 300, $50"
result = re.findall(r"(?<!\$)\b\d+\b", text)
print("Non-dollar numbers:", result)  # ['300']

# ------------------------------------------------------------------
# 5.5  Practical: Password validation
# ------------------------------------------------------------------
print("\n--- 5.5 Password validation ---")


def validate_password(password):
    """Check if a password meets security requirements.

    Requirements:
    - At least 8 characters
    - Contains at least one uppercase letter
    - Contains at least one lowercase letter
    - Contains at least one digit
    - Contains at least one special character
    """
    checks = {
        "length >= 8": len(password) >= 8,
        "has uppercase": bool(re.search(r"(?=.*[A-Z])", password)),
        "has lowercase": bool(re.search(r"(?=.*[a-z])", password)),
        "has digit": bool(re.search(r"(?=.*\d)", password)),
        "has special": bool(
            re.search(r"(?=.*[!@#$%^&*(),.?\":{}|<>])", password)
        ),
    }

    all_passed = all(checks.values())
    return all_passed, checks


passwords = ["hello", "Hello123", "Hello123!", "H3llo!World"]
for pwd in passwords:
    valid, checks = validate_password(pwd)
    status = "PASS" if valid else "FAIL"
    failed = [k for k, v in checks.items() if not v]
    if failed:
        print(f"  {status}: '{pwd}' - missing: {failed}")
    else:
        print(f"  {status}: '{pwd}' - all checks passed!")


# ============================================================
# SECTION 6: FLAGS
# ============================================================
print("\n" + "=" * 70)
print("SECTION 6: FLAGS")
print("=" * 70)

# Flags modify how the regex engine behaves.
# Pass them as the third argument or combine with |.

# ------------------------------------------------------------------
# 6.1  re.IGNORECASE (re.I)
# ------------------------------------------------------------------
# Makes matching case-insensitive.

print("\n--- 6.1 re.IGNORECASE ---")

text = "Python PYTHON python PyThOn"
result = re.findall(r"python", text, re.IGNORECASE)
print("Case-insensitive:", result)
# ['Python', 'PYTHON', 'python', 'PyThOn']

# ------------------------------------------------------------------
# 6.2  re.MULTILINE (re.M)
# ------------------------------------------------------------------
# Makes ^ match the start of EACH LINE (not just the string start)
# and $ match the end of EACH LINE.

print("\n--- 6.2 re.MULTILINE ---")

text = """First line
Second line
Third line"""

# Without MULTILINE: ^ only matches the very start
result = re.findall(r"^\w+", text)
print("Without MULTILINE:", result)  # ['First']

# With MULTILINE: ^ matches start of each line
result = re.findall(r"^\w+", text, re.MULTILINE)
print("With MULTILINE:", result)  # ['First', 'Second', 'Third']

# ------------------------------------------------------------------
# 6.3  re.DOTALL (re.S)
# ------------------------------------------------------------------
# Makes the dot (.) match EVERYTHING including newlines.

print("\n--- 6.3 re.DOTALL ---")

text = "<div>\nHello World\n</div>"

# Without DOTALL: . does not match \n
result = re.findall(r"<div>(.+)</div>", text)
print("Without DOTALL:", result)  # []

# With DOTALL: . matches \n too
result = re.findall(r"<div>(.+)</div>", text, re.DOTALL)
print("With DOTALL:", result)  # ['\nHello World\n']

# ------------------------------------------------------------------
# 6.4  re.VERBOSE (re.X) — readable complex patterns
# ------------------------------------------------------------------
# Allows you to write regex with comments and whitespace for
# readability.  Whitespace is ignored unless escaped or in [].

print("\n--- 6.4 re.VERBOSE ---")

# A complex phone number pattern, made readable:
phone_pattern = re.compile(r"""
    ^                   # start of string
    (\+\d{1,2}\s?)?     # optional country code: +1 or +44
    \(?                 # optional opening paren
    (\d{3})             # area code: 3 digits
    \)?                 # optional closing paren
    [-.\s]?             # optional separator: dash, dot, or space
    (\d{3})             # first 3 digits
    [-.\s]?             # optional separator
    (\d{4})             # last 4 digits
    $                   # end of string
""", re.VERBOSE)

test_numbers = [
    "555-123-4567",
    "(555) 123-4567",
    "+1 555.123.4567",
    "5551234567",
    "12345",           # too short
]

for num in test_numbers:
    m = phone_pattern.search(num)
    status = "MATCH" if m else "NO MATCH"
    print(f"  {status}: {num}")

# Combining flags with |
result = re.findall(
    r"hello",
    "Hello\nhello\nHELLO",
    re.IGNORECASE | re.MULTILINE
)
print("\nCombined flags:", result)


# ============================================================
# SECTION 7: COMMON PATTERNS LIBRARY
# ============================================================
print("\n" + "=" * 70)
print("SECTION 7: COMMON PATTERNS LIBRARY")
print("=" * 70)

# ------------------------------------------------------------------
# 7.1  Compiled patterns: re.compile()
# ------------------------------------------------------------------
# If you use the same pattern many times, compile it first.
# This avoids re-parsing the pattern on every call.
# Think of it like baking: compile = preheat the oven once,
# then bake many cookies.

print("\n--- 7.1 re.compile() ---")

email_pattern = re.compile(
    r"[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}"
)

texts = [
    "Contact: alice@example.com",
    "No email here!",
    "Two: bob@test.org and carol@test.co.uk",
]

for text in texts:
    found = email_pattern.findall(text)
    print(f"  '{text}' -> {found}")

# ------------------------------------------------------------------
# 7.2  Common patterns
# ------------------------------------------------------------------
print("\n--- 7.2 Common patterns ---")

# --- Email ---
EMAIL = re.compile(
    r"[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}"
)

# --- URL ---
URL = re.compile(
    r"https?://[a-zA-Z0-9.-]+(?:\.[a-zA-Z]{2,})"
    r"(?:/[a-zA-Z0-9._~:/?#\[\]@!$&'()*+,;=-]*)?"
)

# --- IPv4 Address ---
IPV4 = re.compile(
    r"\b(?:\d{1,3}\.){3}\d{1,3}\b"
)

# --- Date (YYYY-MM-DD) ---
DATE_ISO = re.compile(
    r"\b\d{4}-(?:0[1-9]|1[0-2])-(?:0[1-9]|[12]\d|3[01])\b"
)

# --- US Phone Number ---
US_PHONE = re.compile(
    r"\(?\d{3}\)?[-.\s]?\d{3}[-.\s]?\d{4}"
)

# Test them all
sample = """
Emails: user@test.com, admin@company.co.uk
URLs: https://python.org, http://example.com/path/to/page
IPs: 192.168.1.1, 10.0.0.255, 999.999.999.999
Dates: 2026-03-19, 2026-12-25, 2026-13-40
Phones: (555) 123-4567, 555.987.6543
"""

print("Emails:", EMAIL.findall(sample))
print("URLs:", URL.findall(sample))
print("IPs:", IPV4.findall(sample))
print("ISO Dates:", DATE_ISO.findall(sample))
print("Phones:", US_PHONE.findall(sample))


# ============================================================
# SECTION 8: PRACTICAL APPLICATIONS
# ============================================================
print("\n" + "=" * 70)
print("SECTION 8: PRACTICAL APPLICATIONS")
print("=" * 70)

# ------------------------------------------------------------------
# 8.1  Log file parsing
# ------------------------------------------------------------------
print("\n--- 8.1 Log file parsing ---")

log_data = """
2026-03-19 10:23:45 ERROR Database connection failed
2026-03-19 10:24:01 INFO  Retrying connection...
2026-03-19 10:24:05 ERROR Timeout after 30 seconds
2026-03-19 10:25:00 INFO  Connection established
2026-03-19 10:25:01 WARN  Slow query detected (2.5s)
"""

# Extract all ERROR lines
log_pattern = re.compile(
    r"(?P<date>\d{4}-\d{2}-\d{2})\s+"
    r"(?P<time>\d{2}:\d{2}:\d{2})\s+"
    r"(?P<level>\w+)\s+"
    r"(?P<message>.+)"
)

print("All log entries:")
for m in log_pattern.finditer(log_data.strip()):
    level = m.group("level")
    marker = "***" if level == "ERROR" else "   "
    print(f"  {marker} [{level}] {m.group('date')} "
          f"{m.group('time')}: {m.group('message')}")

# Count by level
print("\nError count:",
      len(re.findall(r"ERROR", log_data)))
print("Warning count:",
      len(re.findall(r"WARN", log_data)))

# ------------------------------------------------------------------
# 8.2  Data cleaning
# ------------------------------------------------------------------
print("\n--- 8.2 Data cleaning ---")

# Remove extra whitespace
messy = "  Hello    World   ,  how   are    you?  "
clean = re.sub(r"\s+", " ", messy).strip()
print(f"  Before: '{messy}'")
print(f"  After:  '{clean}'")

# Standardize phone numbers to XXX-XXX-XXXX format
phones = [
    "(555) 123 4567",
    "555.123.4567",
    "5551234567",
    "555 123-4567",
]
print("\nStandardized phone numbers:")
for phone in phones:
    digits = re.sub(r"\D", "", phone)  # remove all non-digits
    if len(digits) == 10:
        formatted = f"{digits[:3]}-{digits[3:6]}-{digits[6:]}"
        print(f"  {phone:20s} -> {formatted}")

# Remove HTML tags
html = "<p>Hello <b>World</b>! Visit <a href='#'>here</a>.</p>"
text_only = re.sub(r"<[^>]+>", "", html)
print(f"\nHTML stripped: '{text_only}'")

# ------------------------------------------------------------------
# 8.3  Input validation
# ------------------------------------------------------------------
print("\n--- 8.3 Input validation ---")


def validate_email(email):
    """Simple email validation."""
    pattern = r"^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$"
    return bool(re.match(pattern, email))


def validate_username(username):
    """Username: 3-20 chars, letters/digits/underscore, start with letter."""
    pattern = r"^[a-zA-Z]\w{2,19}$"
    return bool(re.match(pattern, username))


def validate_hex_color(color):
    """Hex color code: #RGB or #RRGGBB."""
    pattern = r"^#([0-9A-Fa-f]{3}|[0-9A-Fa-f]{6})$"
    return bool(re.match(pattern, color))


# Test email validation
test_emails = [
    "alice@example.com",
    "bob.smith@company.co.uk",
    "@invalid.com",
    "no-at-sign",
    "user@.com",
]
print("Email validation:")
for email in test_emails:
    valid = validate_email(email)
    mark = "VALID" if valid else "INVALID"
    print(f"  {mark}: {email}")

# Test username validation
test_usernames = ["alice", "Bob_123", "a", "123abc", "valid_user_name"]
print("\nUsername validation:")
for name in test_usernames:
    valid = validate_username(name)
    mark = "VALID" if valid else "INVALID"
    print(f"  {mark}: {name}")

# Test hex color validation
test_colors = ["#FFF", "#ff0000", "#12345G", "FF0000", "#1234"]
print("\nHex color validation:")
for color in test_colors:
    valid = validate_hex_color(color)
    mark = "VALID" if valid else "INVALID"
    print(f"  {mark}: {color}")

# ------------------------------------------------------------------
# 8.4  Find and replace with functions
# ------------------------------------------------------------------
# re.sub can take a FUNCTION as the replacement.  The function
# receives a Match object and returns the replacement string.
# This is incredibly powerful for dynamic replacements.

print("\n--- 8.4 Find and replace with functions ---")


# Example: double every number in a string
def double_numbers(match):
    """Double the matched number."""
    num = int(match.group())
    return str(num * 2)


text = "I have 3 cats and 5 dogs and 100 fish"
result = re.sub(r"\d+", double_numbers, text)
print(f"  Original: {text}")
print(f"  Doubled:  {result}")
# I have 6 cats and 10 dogs and 200 fish


# Example: title-case all words longer than 3 characters
def smart_title(match):
    """Capitalize the matched word."""
    return match.group().capitalize()


text = "the quick brown fox jumps over the lazy dog"
result = re.sub(r"\b\w{4,}\b", smart_title, text)
print(f"\n  Original: {text}")
print(f"  Titled:   {result}")
# the Quick Brown fox Jumps Over the Lazy dog

# ------------------------------------------------------------------
# 8.5  Practical: Extract data from structured text
# ------------------------------------------------------------------
print("\n--- 8.5 Extract structured data ---")

receipt = """
RECEIPT #12345
Date: 2026-03-19
---
Apple        x3    $1.50
Bread        x1    $3.99
Milk         x2    $5.98
Coffee       x1    $12.99
---
Total: $24.46
"""

item_pattern = re.compile(
    r"^(?P<item>\w+)\s+x(?P<qty>\d+)\s+\$(?P<price>[\d.]+)$",
    re.MULTILINE,
)

print("Items on receipt:")
total_calculated = 0.0
for m in item_pattern.finditer(receipt):
    item = m.group("item")
    qty = int(m.group("qty"))
    price = float(m.group("price"))
    total_calculated += price
    print(f"  {item:12s} qty={qty}  price=${price:.2f}")

receipt_total = re.search(r"Total: \$([\d.]+)", receipt)
if receipt_total:
    print(f"Receipt total: ${receipt_total.group(1)}")
    print(f"Calculated:    ${total_calculated:.2f}")


# ============================================================
# EXERCISES
# ============================================================
print("\n" + "=" * 70)
print("EXERCISES")
print("=" * 70)

print("""
Exercise 1: Extract All Hashtags
---------------------------------
Write a function extract_hashtags(text) that returns a list of all
hashtags in a social media post.  A hashtag starts with # followed
by one or more word characters.

    extract_hashtags("Love #Python and #regex! #100DaysOfCode")
    -> ['#Python', '#regex', '#100DaysOfCode']

Hint: use re.findall with pattern r"#\\w+"


Exercise 2: Validate and Parse an IP Address
----------------------------------------------
Write a function parse_ip(ip_string) that:
  1. Validates that the string is a valid IPv4 address
     (each octet 0-255, four octets separated by dots).
  2. Returns a tuple of four integers if valid, or None if invalid.

    parse_ip("192.168.1.1")   -> (192, 168, 1, 1)
    parse_ip("999.0.0.1")     -> None
    parse_ip("1.2.3")         -> None

Hint: first match with a regex, then validate each octet's range.


Exercise 3: Censor Bad Words
------------------------------
Write a function censor(text, bad_words) that replaces every
occurrence of each bad word with asterisks of the same length.
The matching should be case-insensitive.

    censor("This is Damn bad", ["damn", "bad"])
    -> "This is **** ***"

Hint: use re.sub with re.IGNORECASE.  Build a pattern like
r"\\b(word1|word2)\\b" and use a replacement function.


Exercise 4: Markdown Bold to HTML
-----------------------------------
Write a function md_bold_to_html(text) that converts Markdown bold
syntax (**text**) to HTML bold syntax (<b>text</b>).

    md_bold_to_html("This is **bold** and **important**")
    -> "This is <b>bold</b> and <b>important</b>"

Hint: use re.sub with the pattern r"\\*\\*(.+?)\\*\\*" and the
replacement r"<b>\\1</b>".


Exercise 5: Log Analyzer
--------------------------
Given a multi-line string of log entries in the format:
    YYYY-MM-DD HH:MM:SS LEVEL Message

Write a function analyze_logs(log_text) that returns a dictionary:
  {
      "total": <int>,
      "errors": <int>,
      "warnings": <int>,
      "error_messages": [<list of error message strings>]
  }

Hint: use re.finditer with named groups to parse each line.
Count levels and collect ERROR messages.
""")

print("File 18_regex.py executed successfully!")
