# ============================================================================
#                     PYTHON STANDARD LIBRARIES
# ============================================================================
# Python comes with a rich set of built-in libraries (the "standard library").
# You don't need to install anything -- just import and use them.
#
# Importing:
#   import module                -> use as module.function()
#   from module import function  -> use as function() directly
#   import module as alias       -> use as alias.function()
#   from module import *         -> import everything (not recommended)
#
# WHY DOES THIS MATTER?
# ---------------------
# The standard library saves you from reinventing the wheel. Need to
# calculate a square root? Don't write your own -- use math.sqrt().
# Need to generate random numbers? Use the random module.
# Python's motto is "batteries included" -- most common tasks are
# already solved for you.
#
# REAL-WORLD ANALOGY:
# Think of the standard library as a well-stocked toolbox. You could
# build a hammer from scratch, but why would you? Just grab the one
# that's already there.
#
# WHICH IMPORT STYLE TO USE?
# - "import math" is safest: you always know where functions come from
#   (math.sqrt makes it clear sqrt comes from math).
# - "from math import sqrt" is fine for specific, well-known functions
#   you use a lot.
# - "from math import *" is DANGEROUS: it dumps everything into your
#   namespace. If two modules have a function with the same name, one
#   silently overwrites the other.
# ============================================================================

# All imports at the top of the file (PEP 8 rule).
# This makes it easy to see what a file depends on at a glance.
import math
import random
import string
import statistics
import itertools
import json
import re
import os
import operator
from datetime import datetime, date, timedelta
from collections import Counter, defaultdict, namedtuple, deque


# ════════════════════════════════════════════════════════════════════════════
#                          1. math MODULE
# ════════════════════════════════════════════════════════════════════════════
# Provides mathematical functions and constants.
# Docs: https://docs.python.org/3/library/math.html
#
# WHY NOT JUST USE +, -, *, /?
# Basic arithmetic operators work for simple math, but you need the
# math module for:
#   - Square roots, powers, logarithms
#   - Trigonometry (sin, cos, tan)
#   - Constants like pi and e
#   - Factorials, combinations, permutations
#   - Rounding with specific behavior (ceil, floor)

print("=" * 60)
print("                  1. math MODULE")
print("=" * 60)

# --- 1.1 Constants ---
# These are mathematical constants you'd normally look up in a textbook.
print(f"math.pi  = {math.pi}")         # 3.141592653589793
print(f"math.e   = {math.e}")          # 2.718281828459045
print(f"math.inf = {math.inf}")        # positive infinity
print(f"math.nan = {math.nan}")        # Not a Number

# WHY math.inf? Useful as an initial value when finding minimums:
# min_val = math.inf  # start with "infinity" so anything is smaller
# WHY math.nan? Represents missing/undefined values in calculations.

# --- 1.2 Basic math functions ---
print(f"\nmath.sqrt(144)   = {math.sqrt(144)}")       # 12.0
print(f"math.pow(2, 10)  = {math.pow(2, 10)}")        # 1024.0
print(f"math.abs -> use built-in abs(-7) = {abs(-7)}")  # 7

# NOTE: math.pow() always returns a float. For integer power, use **:
print(f"2 ** 10 = {2 ** 10}")           # 1024 (integer)
print(f"math.pow(2,10) = {math.pow(2, 10)}")  # 1024.0 (float)

# --- 1.3 Rounding functions ---
# Python has FOUR ways to round, and they all behave differently!
# This is a common source of bugs, so learn the differences.
print(f"\nmath.ceil(4.2)   = {math.ceil(4.2)}")       # 5  (round UP)
print(f"math.floor(4.8)  = {math.floor(4.8)}")        # 4  (round DOWN)
print(f"math.trunc(4.9)  = {math.trunc(4.9)}")        # 4  (remove decimal)
print(f"round(4.567, 2)  = {round(4.567, 2)}")        # 4.57 (built-in)

# COMMON CONFUSION: ceil vs floor vs trunc for NEGATIVE numbers
print("\nRounding negative numbers (watch carefully!):")
print(f"math.ceil(-4.2)  = {math.ceil(-4.2)}")    # -4 (toward +inf)
print(f"math.floor(-4.2) = {math.floor(-4.2)}")   # -5 (toward -inf)
print(f"math.trunc(-4.2) = {math.trunc(-4.2)}")   # -4 (toward zero)
# ceil goes UP (toward positive infinity): -4.2 -> -4
# floor goes DOWN (toward negative infinity): -4.2 -> -5
# trunc goes toward ZERO: -4.2 -> -4

# --- 1.4 Logarithms ---
# Logarithms answer: "What power do I raise the base to, to get this?"
# log(x) = "What power of e gives x?"
# log10(x) = "What power of 10 gives x?"
# log2(x) = "What power of 2 gives x?"
print(f"\nmath.log(math.e)   = {math.log(math.e)}")    # 1.0 (ln(e)=1)
print(f"math.log10(1000)   = {math.log10(1000)}")      # 3.0 (10^3=1000)
print(f"math.log2(1024)    = {math.log2(1024)}")        # 10.0 (2^10=1024)
print(f"math.log(8, 2)     = {math.log(8, 2)}")         # 3.0 (2^3=8)

# --- 1.5 Trigonometry (angles in RADIANS) ---
# IMPORTANT: Python trig functions use RADIANS, not degrees!
# 360 degrees = 2*pi radians
# To convert: use math.radians(degrees) or math.degrees(radians)
print(f"\nmath.sin(math.pi/2) = {math.sin(math.pi/2)}")   # 1.0
print(f"math.cos(0)         = {math.cos(0)}")              # 1.0
print(f"math.tan(math.pi/4) = {math.tan(math.pi/4):.4f}")  # 1.0000

# Convert degrees <-> radians
print(f"math.radians(180) = {math.radians(180):.4f}")     # 3.1416
print(f"math.degrees(math.pi) = {math.degrees(math.pi)}")  # 180.0

# --- 1.6 Other useful functions ---
print(f"\nmath.factorial(6) = {math.factorial(6)}")     # 720 (6!)
print(f"math.gcd(48, 18)  = {math.gcd(48, 18)}")      # 6
print(f"math.comb(10, 3)  = {math.comb(10, 3)}")       # 120 (combinations)
print(f"math.perm(10, 3)  = {math.perm(10, 3)}")       # 720 (permutations)
print(f"math.isqrt(50)    = {math.isqrt(50)}")          # 7 (integer sqrt)
print(f"math.hypot(3, 4)  = {math.hypot(3, 4)}")        # 5.0 (hypotenuse)

# WHY math.hypot? It calculates sqrt(x^2 + y^2) which is the
# distance between two points, or the hypotenuse of a right triangle.
# Remember the Pythagorean theorem: a^2 + b^2 = c^2

# --- Example: Distance between two points ---


def distance(x1, y1, x2, y2):
    """Calculate the Euclidean distance between two 2D points."""
    return math.hypot(x2 - x1, y2 - y1)


print(f"\nDistance (0,0)->(3,4) = {distance(0, 0, 3, 4)}")     # 5.0
print(f"Distance (1,2)->(4,6) = {distance(1, 2, 4, 6):.2f}")  # 5.00

# --- Example: Check if a number is prime ---


def is_prime(n):
    """Check if n is a prime number using math.isqrt."""
    if n < 2:
        return False
    # We only need to check up to sqrt(n)
    for i in range(2, math.isqrt(n) + 1):
        if n % i == 0:
            return False
    return True


primes = [n for n in range(2, 30) if is_prime(n)]
print(f"Primes under 30: {primes}")


# ════════════════════════════════════════════════════════════════════════════
#                         2. random MODULE
# ════════════════════════════════════════════════════════════════════════════
# Generates pseudo-random numbers for simulations, games, sampling, etc.
# Docs: https://docs.python.org/3/library/random.html
#
# WHY "PSEUDO-RANDOM"?
# Computers can't generate truly random numbers. They use a mathematical
# formula (algorithm) that LOOKS random but is actually deterministic.
# If you start with the same "seed", you get the same sequence.
# This is actually useful for testing: set a seed to get reproducible
# results every time.
#
# WARNING: For security-sensitive work (passwords, encryption keys),
# use the 'secrets' module instead of 'random'. The random module is
# predictable if someone knows the seed!

print("\n" + "=" * 60)
print("                 2. random MODULE")
print("=" * 60)

# Set a seed for reproducible results (useful for testing/debugging).
# With seed(42), every run of this script produces the same "random"
# numbers, making it easier to debug and compare outputs.
random.seed(42)

# --- 2.1 Random integers ---
print(f"randint(1, 10)     = {random.randint(1, 10)}")
# randint(a, b): random integer N such that a <= N <= b (inclusive!)

print(f"randrange(0, 100, 5) = {random.randrange(0, 100, 5)}")
# randrange(start, stop, step): like random.choice(range(start, stop, step))
# Only returns multiples of 5 between 0 and 99.

# --- 2.2 Random floats ---
print(f"\nrandom()           = {random.random():.4f}")
# random(): float in [0.0, 1.0) -- includes 0 but NOT 1

print(f"uniform(1.5, 9.5)  = {random.uniform(1.5, 9.5):.4f}")
# uniform(a, b): float in [a, b] -- includes both endpoints

# --- 2.3 Working with sequences ---
colors = ["red", "green", "blue", "yellow", "purple"]

# choice: pick ONE random element
print(f"\nchoice(colors)     = {random.choice(colors)}")

# sample: pick N UNIQUE elements (without replacement)
# Like drawing cards from a deck -- once drawn, it's gone.
print(f"sample(colors, 3)  = {random.sample(colors, 3)}")

# choices: pick N elements WITH replacement (can repeat)
# Like rolling a die -- you can get the same number again.
print(f"choices(colors, k=4) = {random.choices(colors, k=4)}")

# COMMON MISTAKE: sample vs choices
# sample(colors, 10) -> ValueError if len(colors) < 10
# choices(colors, k=10) -> works fine, may repeat elements

# shuffle: rearrange list IN PLACE (modifies the original list!)
deck = list(range(1, 6))
random.shuffle(deck)
print(f"shuffle([1..5])    = {deck}")

# IMPORTANT: shuffle modifies the list in place and returns None!
# result = random.shuffle(deck)  # result is None, NOT the shuffled list!
# If you need a shuffled COPY: shuffled = random.sample(deck, len(deck))

# --- 2.4 Random with weights ---
# choices() supports weighted selection.
# WHY? Think of a game where enemies drop items:
#   Common item: 60% chance, Rare item: 30%, Legendary: 10%
outcomes = ["win", "lose", "draw"]
weights = [20, 60, 20]     # lose is 3x more likely than win or draw
results = random.choices(outcomes, weights=weights, k=10)
print(f"\nWeighted choices (10 picks): {results}")

# --- Example: Dice simulator ---
print("\n--- Dice Roll Simulation (1000 rolls) ---")
rolls = [random.randint(1, 6) for _ in range(1000)]
for face in range(1, 7):
    count = rolls.count(face)
    bar = "#" * (count // 10)
    print(f"  {face}: {count:3} {bar}")
# Each face should appear roughly 167 times (1000/6).
# Deviations are normal -- that's randomness!

# --- Example: Random password generator ---


def generate_password(length=12):
    """Generate a random password with letters, digits, and symbols."""
    chars = string.ascii_letters + string.digits + string.punctuation
    return "".join(random.choices(chars, k=length))


print(f"\nRandom password: {generate_password()}")
print(f"Random password: {generate_password(16)}")

# --- Example: Coin flip simulator ---
print("\n--- Coin Flip (100 flips) ---")
flips = random.choices(["Heads", "Tails"], k=100)
heads = flips.count("Heads")
tails = flips.count("Tails")
print(f"Heads: {heads}, Tails: {tails}")


# ════════════════════════════════════════════════════════════════════════════
#                       3. statistics MODULE
# ════════════════════════════════════════════════════════════════════════════
# Provides functions for statistical calculations.
# Docs: https://docs.python.org/3/library/statistics.html
#
# WHY NOT JUST WRITE YOUR OWN?
# You could calculate mean as sum(data)/len(data), but the statistics
# module handles edge cases (empty data, single item) and provides
# correct implementations of standard deviation (sample vs population).
#
# KEY TERMS FOR BEGINNERS:
# - Mean:     the average (sum of values / count of values)
# - Median:   the middle value when sorted
# - Mode:     the most frequently occurring value
# - Stdev:    how spread out the values are from the mean
# - Variance: stdev squared

print("\n" + "=" * 60)
print("               3. statistics MODULE")
print("=" * 60)

data = [4, 8, 6, 5, 3, 7, 9, 2, 8, 6]
print(f"Data: {data}")

print(f"\nmean (average):      {statistics.mean(data)}")
print(f"median (middle):     {statistics.median(data)}")
print(f"mode (most common):  {statistics.mode(data)}")
print(f"stdev (std dev):     {statistics.stdev(data):.4f}")
print(f"variance:            {statistics.variance(data):.4f}")
print(f"pvariance:           {statistics.pvariance(data):.4f}")

# IMPORTANT: stdev vs pstdev, variance vs pvariance
# - stdev / variance = SAMPLE standard deviation (divides by N-1)
#   Use when your data is a sample of a larger population.
# - pstdev / pvariance = POPULATION standard deviation (divides by N)
#   Use when your data IS the entire population.
# When in doubt, use sample (stdev/variance) -- it's more conservative.

# Quantiles: divide the data into equal-sized groups
print(f"quantiles (quartiles): {statistics.quantiles(data)}")
# Returns 3 values: Q1 (25th percentile), Q2 (median), Q3 (75th)

# Harmonic mean (useful for rates/speeds)
# WHY? If you drive 60 km/h for one leg and 120 km/h for another,
# the average speed is NOT (60+120)/2 = 90. It's the harmonic mean!
speeds = [60, 80, 120]
print(f"harmonic_mean({speeds}): "
      f"{statistics.harmonic_mean(speeds):.2f}")

# --- Example: Compare mean, median, and mode ---
print("\n--- Mean vs Median (handling outliers) ---")
salaries = [30000, 35000, 40000, 42000, 45000, 1000000]
print(f"Salaries: {salaries}")
print(f"Mean:   ${statistics.mean(salaries):,.0f}")    # skewed by outlier
print(f"Median: ${statistics.median(salaries):,.0f}")  # more representative
# The CEO's $1M salary pulls the mean way up, but the median stays
# close to what most people actually earn. This is why news reports
# often use median household income instead of mean.


# ════════════════════════════════════════════════════════════════════════════
#                       4. datetime MODULE
# ════════════════════════════════════════════════════════════════════════════
# Working with dates, times, and time intervals.
# Docs: https://docs.python.org/3/library/datetime.html
#
# WHY IS THIS ITS OWN MODULE?
# Dates and times are surprisingly complex:
#   - Months have different numbers of days
#   - Leap years exist
#   - Time zones complicate everything
#   - Date formatting varies by country (MM/DD vs DD/MM)
# The datetime module handles all of this for you.
#
# KEY CLASSES:
#   date     -> just a date (year, month, day)
#   time     -> just a time (hour, minute, second)
#   datetime -> both date and time combined
#   timedelta -> a duration (difference between two dates/times)

print("\n" + "=" * 60)
print("               4. datetime MODULE")
print("=" * 60)

# --- 4.1 Current date and time ---
now = datetime.now()
today = date.today()
print(f"Now:   {now}")
print(f"Today: {today}")

# You can access individual components:
print(f"Year: {now.year}, Month: {now.month}, Day: {now.day}")
print(f"Hour: {now.hour}, Minute: {now.minute}, "
      f"Second: {now.second}")

# --- 4.2 Creating specific dates ---
birthday = date(2000, 5, 15)
print(f"\nBirthday: {birthday}")
print(f"Year: {birthday.year}, Month: {birthday.month}, "
      f"Day: {birthday.day}")

# Creating a specific datetime
new_year = datetime(2026, 1, 1, 0, 0, 0)
print(f"New Year: {new_year}")

# --- 4.3 Formatting dates -> string ---
# strftime = "string format time" -- converts datetime to string.
# You provide a format string with special codes.
print(f"\nFormatted: {now.strftime('%Y-%m-%d %H:%M:%S')}")
print(f"Readable:  {now.strftime('%B %d, %Y')}")
print(f"Short:     {now.strftime('%d/%m/%Y')}")
print(f"Day name:  {now.strftime('%A')}")

# Common format codes:
# %Y = 4-digit year   %m = month (01-12)  %d = day (01-31)
# %H = hour (00-23)   %M = minute (00-59) %S = second (00-59)
# %A = weekday name   %B = month name     %p = AM/PM
# %I = hour (01-12)   %y = 2-digit year
#
# MEMORY TRICK:
# Capital letters = longer/fuller format (Y=4-digit, B=full month name)
# Lowercase letters = shorter format (y=2-digit, b=abbreviated month)

# --- 4.4 Parsing strings -> date ---
# strptime = "string parse time" -- converts string to datetime.
# COMMON MISTAKE: strftime vs strptime
#   strftime -> datetime TO string (f = format)
#   strptime -> string TO datetime (p = parse)
date_str = "2025-12-25"
christmas = datetime.strptime(date_str, "%Y-%m-%d")
print(f"\nParsed: {christmas}")

# Another parsing example:
date_str2 = "March 15, 2026"
parsed2 = datetime.strptime(date_str2, "%B %d, %Y")
print(f"Parsed '{date_str2}': {parsed2}")

# --- 4.5 Date arithmetic with timedelta ---
# timedelta represents a DURATION -- a difference in time.
# You can add or subtract timedeltas from dates/datetimes.
print("\n--- timedelta ---")
future = today + timedelta(days=30)
past = today - timedelta(weeks=2)
print(f"30 days from now:  {future}")
print(f"2 weeks ago:       {past}")

# Difference between dates gives you a timedelta
diff = date(2026, 12, 31) - today
print(f"Days until end of 2026: {diff.days}")

# You can create timedeltas with various units:
td = timedelta(days=1, hours=6, minutes=30)
print(f"1 day, 6 hours, 30 minutes = {td}")
print(f"Total seconds: {td.total_seconds()}")

# --- Example: Age calculator ---


def calculate_age(birth_date):
    """Calculate age in years from a birth date."""
    today_date = date.today()
    age = today_date.year - birth_date.year
    # Subtract 1 if birthday hasn't happened yet this year
    if (today_date.month, today_date.day) < (
        birth_date.month, birth_date.day
    ):
        age -= 1
    return age


print(f"\nAge (born 2000-05-15): "
      f"{calculate_age(date(2000, 5, 15))}")

# --- Example: Days until next birthday ---


def days_until_birthday(birth_date):
    """Calculate days until your next birthday."""
    today_date = date.today()
    next_bday = birth_date.replace(year=today_date.year)
    if next_bday < today_date:
        next_bday = next_bday.replace(year=today_date.year + 1)
    return (next_bday - today_date).days


print(f"Days until May 15 birthday: "
      f"{days_until_birthday(date(2000, 5, 15))}")


# ════════════════════════════════════════════════════════════════════════════
#                         5. os MODULE
# ════════════════════════════════════════════════════════════════════════════
# Interact with the operating system: files, directories, environment.
# Docs: https://docs.python.org/3/library/os.html
#
# WHY? Your Python program runs inside an operating system (Windows,
# macOS, Linux). The os module lets you:
#   - Find out where you are (current directory)
#   - List files in a folder
#   - Create/delete folders
#   - Build file paths that work on any OS
#   - Read environment variables (like PATH, HOME)

print("\n" + "=" * 60)
print("                   5. os MODULE")
print("=" * 60)

# --- 5.1 Current directory ---
print(f"Current dir:   {os.getcwd()}")

# --- 5.2 List files in a directory ---
files = os.listdir(".")
print(f"Files here:    {files[:5]}...")   # show first 5

# --- 5.3 Path operations (os.path) ---
# os.path functions work correctly on ALL operating systems.
# Windows uses \ for paths, Unix/Mac uses /. os.path handles this.
filepath = os.path.join(
    "Users", "canak", "Desktop", "workspace",
    "python", "dersler", "learning", "01_loops.py"
)
print(f"\nbasename:  {os.path.basename(filepath)}")
print(f"dirname:   {os.path.dirname(filepath)}")
print(f"extension: {os.path.splitext(filepath)}")

# Check if files/directories exist (very important before reading!)
print(f"exists '.': {os.path.exists('.')}")
print(f"isdir '.':  {os.path.isdir('.')}")

# --- 5.4 Joining paths (cross-platform) ---
# ALWAYS use os.path.join() instead of string concatenation for paths.
# WHY? "home" + "/" + "user" breaks on Windows (which uses \).
# os.path.join handles the correct separator automatically.
new_path = os.path.join("home", "user", "documents", "file.txt")
print(f"\nJoined path: {new_path}")

# --- 5.5 Environment variables ---
# Environment variables are system-wide settings.
# HOME = your home directory, PATH = where to find programs, etc.
home = os.environ.get("HOME", "Not found")
print(f"HOME:        {home}")
# Use .get() with a default to avoid KeyError if the variable
# doesn't exist. This is safer than os.environ["HOME"].

# --- 5.6 Creating directories ---
# os.makedirs creates nested directories (like mkdir -p in Unix).
# exist_ok=True means "don't error if it already exists."
# os.makedirs("new_folder/sub_folder", exist_ok=True)
# os.mkdir("single_folder")  # creates only one level

# --- 5.7 Useful os functions ---
print(f"\nos.sep = '{os.sep}'")             # path separator (/ or \)
print(f"os.linesep = {repr(os.linesep)}")   # line ending (\n or \r\n)
# Windows line ending is \r\n, Unix/Mac is \n. This matters for
# text file processing!


# ════════════════════════════════════════════════════════════════════════════
#                       6. string MODULE
# ════════════════════════════════════════════════════════════════════════════
# Useful string constants and utilities.
#
# WHY? Instead of typing out "abcdefghijklmnopqrstuvwxyz" yourself
# (and risking a typo!), just use string.ascii_lowercase.

print("\n" + "=" * 60)
print("                 6. string MODULE")
print("=" * 60)

print(f"ascii_lowercase: {string.ascii_lowercase}")
print(f"ascii_uppercase: {string.ascii_uppercase}")
print(f"ascii_letters:   {string.ascii_letters}")    # both combined
print(f"digits:          {string.digits}")
print(f"punctuation:     {string.punctuation}")
print(f"whitespace:      {repr(string.whitespace)}")

# --- Example: Remove punctuation from text ---
text = "Hello, World! How's it going? Fine... thanks!"
clean = text.translate(str.maketrans("", "", string.punctuation))
print(f"\nOriginal: {text}")
print(f"Cleaned:  {clean}")
# str.maketrans("", "", string.punctuation) creates a translation table
# that maps every punctuation character to None (deletion).

# --- Example: Check if a string contains only allowed characters ---


def is_valid_username(username):
    """Username must be letters, digits, or underscores only."""
    allowed = string.ascii_letters + string.digits + "_"
    return all(ch in allowed for ch in username)


test_names = ["alice_99", "bob!", "charlie smith", "valid_User"]
for name in test_names:
    print(f"  '{name}' valid: {is_valid_username(name)}")


# ════════════════════════════════════════════════════════════════════════════
#                     7. collections MODULE
# ════════════════════════════════════════════════════════════════════════════
# Specialized container data types beyond built-in list, dict, tuple.
#
# WHY? The built-in types are great, but sometimes you need something
# more specific:
#   - Counter: count things without writing loops
#   - defaultdict: dict that auto-creates missing keys
#   - namedtuple: tuple with named fields (readable + efficient)
#   - deque: fast append/pop on BOTH ends (list is slow on the left)

print("\n" + "=" * 60)
print("              7. collections MODULE")
print("=" * 60)

# --- 7.1 Counter: count occurrences automatically ---
# Instead of writing a loop with a dict to count things, use Counter.
print("--- Counter ---")
words = "the cat sat on the mat the cat ate the rat".split()
word_counts = Counter(words)
print(f"Counts:       {word_counts}")
print(f"Most common:  {word_counts.most_common(3)}")   # top 3

letters = Counter("mississippi")
print(f"Letter count: {letters}")

# Counter arithmetic:
# You can add, subtract, and compare Counters!
basket_a = Counter(apples=3, oranges=2)
basket_b = Counter(apples=1, oranges=5, bananas=2)
combined = basket_a + basket_b
print(f"\nBasket A: {dict(basket_a)}")
print(f"Basket B: {dict(basket_b)}")
print(f"Combined: {dict(combined)}")

# --- 7.2 defaultdict: dict with default values ---
# REAL-WORLD ANALOGY:
# A normal dict is like a mailbox system where you must first CREATE
# a mailbox before putting mail in it. defaultdict automatically
# creates the mailbox the first time you try to put mail in.
print("\n--- defaultdict ---")

# Normal dict approach (verbose):
# grouped = {}
# for subject, name in students:
#     if subject not in grouped:
#         grouped[subject] = []    # must create the list first!
#     grouped[subject].append(name)

# defaultdict approach (clean):
grouped = defaultdict(list)     # missing key -> empty list
students_list = [
    ("Math", "Alice"),
    ("Science", "Bob"),
    ("Math", "Charlie"),
    ("Science", "Diana"),
]
for subject, name in students_list:
    grouped[subject].append(name)  # no need to check if key exists!
print(f"Grouped: {dict(grouped)}")

# defaultdict with int (starts at 0) -- perfect for counting
counter = defaultdict(int)
for word in "hello world hello python hello".split():
    counter[word] += 1     # missing key starts at 0, then +1
print(f"Counter: {dict(counter)}")

# defaultdict with set -- collect unique values
unique_cities = defaultdict(set)
people = [
    ("Alice", "Istanbul"), ("Bob", "Ankara"),
    ("Alice", "Ankara"), ("Bob", "Ankara"),
]
for person, city in people:
    unique_cities[person].add(city)
print(f"Unique cities: {dict(unique_cities)}")

# --- 7.3 namedtuple: tuple with named fields ---
# REAL-WORLD ANALOGY:
# A regular tuple is like a row in a spreadsheet with no headers.
# A namedtuple is like a row WITH headers -- much easier to read.
print("\n--- namedtuple ---")
Point = namedtuple("Point", ["x", "y"])
p = Point(3, 5)
print(f"Point: {p}")
print(f"x={p.x}, y={p.y}")
# You can still use index access: p[0] is the same as p.x

Student = namedtuple("Student", ["name", "grade", "age"])
s = Student("Alice", 90, 21)
print(f"Student: {s.name}, Grade: {s.grade}")

# WHY namedtuple instead of a dict?
# - Less memory (like a tuple)
# - Immutable (can't accidentally change values)
# - Can be used as dict keys or set members
# - Still readable with named fields

# --- 7.4 deque: double-ended queue ---
# REAL-WORLD ANALOGY:
# A list is like a line of people. Adding someone to the END is fast,
# but adding to the FRONT means everyone has to shift over (slow!).
# A deque is like a line where you can quickly add/remove from BOTH ends.
print("\n--- deque ---")
dq = deque([1, 2, 3, 4, 5])
dq.appendleft(0)         # add to left: O(1) -- instant!
dq.append(6)             # add to right: O(1)
print(f"After appends: {list(dq)}")

dq.popleft()              # remove from left: O(1) -- instant!
dq.pop()                  # remove from right: O(1)
print(f"After pops:    {list(dq)}")

dq.rotate(2)              # rotate right by 2
print(f"After rotate(2): {list(dq)}")

# WHY deque instead of list?
# list.insert(0, x) is O(n) -- slow for large lists!
# deque.appendleft(x) is O(1) -- always fast!
# Use deque when you frequently add/remove from both ends.

# deque with maxlen -- automatic size limit
recent = deque(maxlen=3)
for item in ["a", "b", "c", "d", "e"]:
    recent.append(item)
    print(f"  Added '{item}': {list(recent)}")
# When full, adding a new item automatically removes the oldest.
# Perfect for "last N items" patterns (recent history, log buffer).


# ════════════════════════════════════════════════════════════════════════════
#                      8. itertools MODULE
# ════════════════════════════════════════════════════════════════════════════
# Tools for efficient iteration: permutations, combinations, chaining, etc.
#
# WHY? These operations come up constantly in math, data science, and
# algorithm problems. Writing them yourself is error-prone.
#
# KEY DISTINCTION:
# - Permutations: ORDER MATTERS. (A, B) != (B, A). "Arrange."
# - Combinations: ORDER DOESN'T MATTER. {A, B} == {B, A}. "Choose."

print("\n" + "=" * 60)
print("               8. itertools MODULE")
print("=" * 60)

# --- 8.1 Permutations (order matters) ---
# "How many ways can I ARRANGE these items?"
# Like: "In how many ways can 3 people sit in 3 chairs?"
perms = list(itertools.permutations([1, 2, 3]))
print(f"Permutations of [1,2,3]: {perms}")
print(f"Count: {len(perms)}")   # 3! = 6

# Permutations of 2 items from 3
# "Choose 2 people from 3 to sit in 2 chairs (order matters)"
perms2 = list(itertools.permutations([1, 2, 3], 2))
print(f"Permutations(3,2): {perms2}")

# --- 8.2 Combinations (order doesn't matter) ---
# "How many ways can I CHOOSE items from a group?"
# Like: "How many ways can I pick 2 fruits from 4?"
combs = list(itertools.combinations([1, 2, 3, 4], 2))
print(f"\nCombinations(4,2): {combs}")
print(f"Count: {len(combs)}")   # C(4,2) = 6

# Combinations with replacement (can repeat)
# Like: "How many ways to pick 2 scoops from 3 flavors, repeats OK?"
combs_r = list(itertools.combinations_with_replacement([1, 2, 3], 2))
print(f"Comb w/ replacement: {combs_r}")

# --- 8.3 product: Cartesian product ---
# Like nested for loops, but more readable.
# product(A, B) gives every possible pair (a, b) where a in A, b in B.
prod = list(itertools.product(["A", "B"], [1, 2, 3]))
print(f"\nProduct: {prod}")

# PRACTICAL USE: Generate all possible configurations
sizes = ["S", "M", "L"]
colors_list = ["Red", "Blue"]
all_variants = list(itertools.product(sizes, colors_list))
print(f"All t-shirt variants: {all_variants}")

# --- 8.4 chain: combine multiple iterables ---
# Like concatenating lists, but works with any iterable and is lazy
# (doesn't create a new list in memory).
combined = list(itertools.chain([1, 2], [3, 4], [5, 6]))
print(f"\nChain: {combined}")   # [1, 2, 3, 4, 5, 6]

# --- 8.5 accumulate: running totals ---
# Each element is the sum of all previous elements.
# Like a running bank balance after deposits.
totals = list(itertools.accumulate([1, 2, 3, 4, 5]))
print(f"Accumulate: {totals}")   # [1, 3, 6, 10, 15]

# You can use other functions too (operator module imported at top):
running_max = list(itertools.accumulate([3, 1, 4, 1, 5], max))
print(f"Running max: {running_max}")   # [3, 3, 4, 4, 5]

running_product = list(
    itertools.accumulate([1, 2, 3, 4, 5], operator.mul)
)
print(f"Running product: {running_product}")  # [1, 2, 6, 24, 120]


# ════════════════════════════════════════════════════════════════════════════
#                       9. json MODULE
# ════════════════════════════════════════════════════════════════════════════
# Read and write JSON data (very common in web APIs and config files).
#
# WHAT IS JSON?
# JSON = JavaScript Object Notation. It's a text format for storing
# structured data. It looks almost exactly like Python dicts and lists:
#   {"name": "Alice", "age": 25, "skills": ["Python", "SQL"]}
#
# WHY? JSON is THE standard data exchange format on the internet.
# Every web API you'll ever use sends and receives JSON. Config files,
# databases, and data pipelines all use JSON.
#
# Python <-> JSON type mapping:
#   Python dict  <-> JSON object {}
#   Python list  <-> JSON array []
#   Python str   <-> JSON string ""
#   Python int   <-> JSON number
#   Python float <-> JSON number
#   Python True  <-> JSON true
#   Python False <-> JSON false
#   Python None  <-> JSON null

print("\n" + "=" * 60)
print("                  9. json MODULE")
print("=" * 60)

# --- 9.1 Python dict -> JSON string ---
# json.dumps() = "dump string" -- convert Python object to JSON string
data = {
    "name": "Alice",
    "age": 25,
    "skills": ["Python", "SQL", "ML"],
    "active": True
}

json_string = json.dumps(data, indent=2)    # pretty-printed
print(f"JSON string:\n{json_string}")

# Without indent: compact single-line format
compact = json.dumps(data)
print(f"\nCompact: {compact}")

# --- 9.2 JSON string -> Python dict ---
# json.loads() = "load string" -- parse JSON string to Python object
json_input = (
    '{"city": "Istanbul", "population": 15000000, '
    '"european": true}'
)
parsed = json.loads(json_input)
print(f"\nParsed: {parsed}")
print(f"City: {parsed['city']}, Pop: {parsed['population']:,}")

# COMMON MISTAKE: JSON uses double quotes only!
# '{"name": "Alice"}' is valid JSON
# "{'name': 'Alice'}" is NOT valid JSON (single quotes!)
# json.loads("{'name': 'Alice'}") -> JSONDecodeError

# COMMON MISTAKE: JSON true/false/null are LOWERCASE
# Python: True, False, None
# JSON:   true, false, null
# json.dumps handles the conversion automatically.

# --- 9.3 Reading/Writing JSON files ---
# json.dump(data, file)  -> write dict to file
# json.load(file)        -> read file into dict
#
# MEMORY TRICK:
#   dumps/loads = string (the 's' stands for string)
#   dump/load = file
#
# with open("data.json", "w") as f:
#     json.dump(data, f, indent=2)
#
# with open("data.json", "r") as f:
#     loaded = json.load(f)

# --- 9.4 Handling special types ---
# json.dumps can't handle datetime, set, etc. by default.
# You need a custom encoder or convert them first:
special_data = {
    "name": "Alice",
    "today": str(today),               # convert date to string
    "hobbies": list({1, 2, 3}),        # convert set to list
}
print(f"\nSpecial types: {json.dumps(special_data)}")


# ════════════════════════════════════════════════════════════════════════════
#                      10. re MODULE (REGEX)
# ════════════════════════════════════════════════════════════════════════════
# Regular expressions for pattern matching in strings.
# Very powerful for searching, validating, and extracting text.
#
# WHAT IS REGEX?
# A regex (regular expression) is a "search pattern" written in a
# special mini-language. Instead of searching for an exact string like
# "555-1234", you can search for a PATTERN like "3 digits, dash,
# 4 digits" which matches ANY phone number in that format.
#
# WHY? When you need to:
#   - Find all phone numbers in a document
#   - Validate an email address format
#   - Extract data from unstructured text
#   - Search-and-replace with patterns
#
# BEGINNER TIP: Regex can look scary. Start simple and build up.
# The r"..." prefix means "raw string" -- backslashes are literal.

print("\n" + "=" * 60)
print("            10. re MODULE (REGEX)")
print("=" * 60)

text = (
    "My phone is 555-1234 and email is user@mail.com. "
    "Call 555-5678 too."
)

# --- 10.1 findall: find all matches ---
# r"\d{3}-\d{4}" means: 3 digits, a dash, then 4 digits
phones = re.findall(r"\d{3}-\d{4}", text)
print(f"Phone numbers: {phones}")

emails = re.findall(r"\S+@\S+", text)
print(f"Emails: {emails}")

# --- 10.2 search: find first match ---
# Returns a Match object (or None if not found).
match = re.search(r"\d{3}-\d{4}", text)
if match:
    print(f"\nFirst phone: {match.group()} "
          f"at position {match.start()}")

# --- 10.3 sub: replace pattern ---
# Like str.replace() but with pattern matching.
censored = re.sub(r"\d{3}-\d{4}", "XXX-XXXX", text)
print(f"Censored: {censored}")

# --- 10.4 split: split by pattern ---
# Like str.split() but with pattern matching.
parts = re.split(r"[,.\s]+", "Hello, World. How are you?")
print(f"Split: {parts}")

# --- 10.5 Common regex patterns ---
# CHEAT SHEET:
# \d  = digit (0-9)        \D  = non-digit
# \w  = word char (a-z,    \W  = non-word char
#        A-Z, 0-9, _)
# \s  = whitespace          \S  = non-whitespace
# .   = any character (except newline)
# *   = 0 or more           + = 1 or more
# ?   = 0 or 1              {n} = exactly n times
# {n,m} = n to m times
# ^   = start of string     $   = end of string
# []  = character set        ()  = capture group
# |   = OR                  \b  = word boundary

# --- 10.6 Practical regex examples ---
print("\n--- Practical regex examples ---")

# Find all words that start with a capital letter
text2 = "Alice met Bob in Istanbul near the Blue Mosque"
capitalized = re.findall(r"\b[A-Z][a-z]*\b", text2)
print(f"Capitalized words: {capitalized}")

# Find all numbers (integers and decimals)
text3 = "Pi is 3.14, e is 2.718, and 42 is the answer"
numbers = re.findall(r"\d+\.?\d*", text3)
print(f"Numbers: {numbers}")

# --- Example: Validate Turkish phone number ---


def is_valid_phone(phone):
    """Validate a Turkish mobile phone number."""
    pattern = r"^0[5]\d{2}\s?\d{3}\s?\d{2}\s?\d{2}$"
    return bool(re.match(pattern, phone))


test_phones = [
    "0532 123 45 67",
    "05321234567",
    "1234567890",
    "0532 123 456",
]
for p in test_phones:
    print(f"  '{p}' -> valid: {is_valid_phone(p)}")


# ============================================================================
#                           EXERCISES
# ============================================================================

# ╔═══════════════════════════════════════════════════════════════════════════╗
# ║ EXERCISE 1 - Circle Calculator (math)                                  ║
# ║                                                                         ║
# ║ Write functions that calculate area, circumference, and arc length      ║
# ║ of a circle given its radius.                                           ║
# ║   area = pi * r^2                                                      ║
# ║   circumference = 2 * pi * r                                           ║
# ║   arc_length(r, angle_degrees) = (angle/360) * 2 * pi * r             ║
# ║                                                                         ║
# ║ Test with radius = 5 and angle = 90                                    ║
# ╚═══════════════════════════════════════════════════════════════════════════╝

print("\n" + "=" * 60)
print("EXERCISE 1 SOLUTION - Circle Calculator")
print("=" * 60)


def circle_area(r):
    """Calculate the area of a circle: pi * r^2."""
    return math.pi * r ** 2


def circle_circumference(r):
    """Calculate the circumference of a circle: 2 * pi * r."""
    return 2 * math.pi * r


def arc_length(r, angle_degrees):
    """Calculate the arc length for a given angle in degrees."""
    return (angle_degrees / 360) * 2 * math.pi * r


r = 5
print(f"Radius: {r}")
print(f"Area:          {circle_area(r):.4f}")
print(f"Circumference: {circle_circumference(r):.4f}")
print(f"Arc (90):      {arc_length(r, 90):.4f}")


# ╔═══════════════════════════════════════════════════════════════════════════╗
# ║ EXERCISE 2 - Card Deck Simulator (random)                              ║
# ║                                                                         ║
# ║ Using the random module:                                                ║
# ║ a) Create a standard 52-card deck (4 suits x 13 ranks)                 ║
# ║ b) Shuffle the deck                                                    ║
# ║ c) Deal 5 cards to each of 4 players                                   ║
# ║ d) Print each player's hand                                            ║
# ╚═══════════════════════════════════════════════════════════════════════════╝

print("\n" + "=" * 60)
print("EXERCISE 2 SOLUTION - Card Deck")
print("=" * 60)

suits = ["Hearts", "Diamonds", "Clubs", "Spades"]
ranks = [
    "2", "3", "4", "5", "6", "7", "8", "9", "10",
    "J", "Q", "K", "A",
]

# a) Create deck using a list comprehension (Cartesian product)
deck_cards = [
    f"{rank} of {suit}" for suit in suits for rank in ranks
]
print(f"Deck size: {len(deck_cards)}")

# b) Shuffle
random.shuffle(deck_cards)

# c) & d) Deal 5 cards to 4 players
for player in range(1, 5):
    hand = [deck_cards.pop() for _ in range(5)]
    print(f"Player {player}: {hand}")

print(f"Cards remaining: {len(deck_cards)}")


# ╔═══════════════════════════════════════════════════════════════════════════╗
# ║ EXERCISE 3 - Data Analysis (statistics + collections)                   ║
# ║                                                                         ║
# ║ Given exam scores for a class:                                          ║
# ║ scores = [45, 78, 92, 67, 88, 55, 72, 95, 38, 83, 91, 60, 75, 82, 70]║
# ║                                                                         ║
# ║ a) Print mean, median, mode, and standard deviation                     ║
# ║ b) Count how many passed (>=60) and failed (<60)                       ║
# ║ c) Assign letter grades and count each using Counter                    ║
# ║ d) Print the grade distribution                                         ║
# ╚═══════════════════════════════════════════════════════════════════════════╝

print("\n" + "=" * 60)
print("EXERCISE 3 SOLUTION - Data Analysis")
print("=" * 60)

scores = [
    45, 78, 92, 67, 88, 55, 72, 95, 38, 83, 91, 60, 75, 82, 70
]

# a) Statistics
print(f"Mean:   {statistics.mean(scores):.1f}")
print(f"Median: {statistics.median(scores)}")
print(f"Stdev:  {statistics.stdev(scores):.2f}")

# b) Pass/Fail
passed = sum(1 for s in scores if s >= 60)
failed = len(scores) - passed
print(f"\nPassed: {passed}, Failed: {failed}")


# c) Letter grades
def get_grade(score):
    """Convert a numeric score to a letter grade."""
    if score >= 90:
        return "A"
    elif score >= 80:
        return "B"
    elif score >= 70:
        return "C"
    elif score >= 60:
        return "D"
    else:
        return "F"


grades = [get_grade(s) for s in scores]
grade_dist = Counter(grades)

# d) Distribution
print("\nGrade Distribution:")
for grade in ["A", "B", "C", "D", "F"]:
    count = grade_dist.get(grade, 0)
    bar = "#" * (count * 3)
    print(f"  {grade}: {count:2} {bar}")


# ╔═══════════════════════════════════════════════════════════════════════════╗
# ║ EXERCISE 4 - Date Calculator (datetime)                                ║
# ║                                                                         ║
# ║ Write functions that:                                                   ║
# ║ a) days_between(date1_str, date2_str) -> number of days between dates  ║
# ║    (format: "YYYY-MM-DD")                                              ║
# ║ b) day_of_week(date_str) -> return the day name                        ║
# ║ c) add_business_days(date_str, n) -> add n weekdays (skip weekends)    ║
# ║                                                                         ║
# ║ Test with various dates.                                                ║
# ╚═══════════════════════════════════════════════════════════════════════════╝

print("\n" + "=" * 60)
print("EXERCISE 4 SOLUTION - Date Calculator")
print("=" * 60)


def days_between(date1_str, date2_str):
    """Calculate the number of days between two date strings."""
    d1 = datetime.strptime(date1_str, "%Y-%m-%d")
    d2 = datetime.strptime(date2_str, "%Y-%m-%d")
    return abs((d2 - d1).days)


def day_of_week(date_str):
    """Return the day name for a given date string."""
    d = datetime.strptime(date_str, "%Y-%m-%d")
    return d.strftime("%A")


def add_business_days(date_str, n):
    """Add n business days (weekdays only) to a date string."""
    current = datetime.strptime(date_str, "%Y-%m-%d").date()
    added = 0
    while added < n:
        current += timedelta(days=1)
        if current.weekday() < 5:    # Mon=0, Tue=1, ..., Fri=4
            added += 1
    return current.strftime("%Y-%m-%d")


print("Days between 2026-01-01 and 2026-12-31: "
      f"{days_between('2026-01-01', '2026-12-31')}")
print(f"Day of week 2026-03-17: {day_of_week('2026-03-17')}")
print("10 business days after 2026-03-17: "
      f"{add_business_days('2026-03-17', 10)}")


# ╔═══════════════════════════════════════════════════════════════════════════╗
# ║ EXERCISE 5 - Lottery Simulator (random + collections)                   ║
# ║                                                                         ║
# ║ Simulate a lottery:                                                     ║
# ║ - 6 numbers drawn from 1-49 (no repeats)                               ║
# ║ - User picks 6 numbers                                                 ║
# ║ - Simulate 10,000 draws and count how many times the user matches      ║
# ║   0, 1, 2, 3, 4, 5, or 6 numbers                                      ║
# ║                                                                         ║
# ║ Print the match distribution.                                           ║
# ╚═══════════════════════════════════════════════════════════════════════════╝

print("\n" + "=" * 60)
print("EXERCISE 5 SOLUTION - Lottery Simulator")
print("=" * 60)

user_numbers = {3, 15, 22, 31, 40, 47}    # user's pick
match_counts = Counter()

for _ in range(10000):
    # Draw 6 unique numbers from 1 to 49
    draw = set(random.sample(range(1, 50), 6))
    # Count matches using set intersection (&)
    matches = len(user_numbers & draw)
    match_counts[matches] += 1

print(f"User numbers: {sorted(user_numbers)}")
print("\nResults after 10,000 draws:")
for matches in range(7):
    count = match_counts.get(matches, 0)
    pct = count / 100
    bar = "#" * int(pct)
    print(f"  {matches} matches: {count:5} ({pct:5.1f}%) {bar}")
# Notice how rare it is to match 5 or 6 numbers!
# That's why lottery jackpots are so hard to win.
