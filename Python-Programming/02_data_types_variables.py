import sys  # noqa: F401 (used in examples below)
import math
import decimal

# ============================================================================
#                   DATA TYPES AND VARIABLES IN PYTHON
# ============================================================================
# This lesson covers the fundamental building blocks of every Python
# program: variables and data types. Understanding these is essential
# before learning anything else -- they are the "atoms" of programming.
#
# HOW TO USE THIS FILE:
# ---------------------
# 1. Read the comments carefully -- they explain concepts in depth.
# 2. Run this file:  python 08_data_types_variables.py
# 3. Study the output and compare it with the code.
# 4. Experiment: change values and re-run to see what happens.
# 5. Complete the exercises at the end.
#
# REAL-WORLD ANALOGY:
# Think of data types as different kinds of containers in a kitchen:
#   - A glass holds liquid (like a float holds decimal numbers)
#   - A box holds solid items (like an int holds whole numbers)
#   - A label on a jar tells you what's inside (like a string holds text)
#   - A light switch is on or off (like a boolean is True or False)
#
# You wouldn't pour soup into a paper bag -- using the right container
# (data type) for the right content matters!
# ============================================================================


# ════════════════════════════════════════════════════════════════════════════
#                         1. VARIABLES
# ════════════════════════════════════════════════════════════════════════════
# A variable is a NAME that refers to a VALUE stored in your computer's
# memory. Think of it as a labeled box where you store data.
#
# REAL-WORLD ANALOGY -- THE LABEL ANALOGY:
# Imagine you have a box. You put a toy car inside it and stick a label
# on the box that says "my_toy". Now whenever you say "my_toy", everyone
# knows you mean the toy car in that box.
#
# If you later remove the toy car and put a teddy bear in the box,
# "my_toy" now refers to the teddy bear. The LABEL stays the same,
# but the CONTENTS changed.
#
# Actually, Python's variables work slightly differently from boxes.
# They're more like sticky notes (labels) that you attach to objects:
#   x = 42    <-- You create the number 42 in memory, then stick a
#                 label "x" on it.
#   y = x     <-- You stick ANOTHER label "y" on the SAME 42.
#   x = 99    <-- You peel the "x" label off 42 and stick it on 99.
#                 "y" still points to 42!
#
# We'll explore this more in the "id() and memory" section below.
#
# CREATING A VARIABLE:
# --------------------
# In Python, you create a variable simply by assigning a value to a name:
#   variable_name = value
#
# No need to declare the type first (unlike Java, C, C++).
# Python figures out the type automatically. This is called
# "dynamic typing" (covered later in this lesson).
#
# VARIABLE NAMING RULES (mandatory):
# -----------------------------------
# 1. Must start with a letter (a-z, A-Z) or underscore (_)
# 2. Can contain letters, digits (0-9), and underscores
# 3. Cannot start with a digit
# 4. Cannot be a Python keyword (if, for, while, class, etc.)
# 5. Case-sensitive: age, Age, and AGE are three different variables
#
# VALID names:    age, _name, student_1, firstName, MAX_SIZE, __init__
# INVALID names:  1student (starts with digit), my-var (hyphen not
#                 allowed), class (keyword), my var (space not allowed)
#
# VARIABLE NAMING CONVENTIONS (recommended by PEP 8):
# ----------------------------------------------------
# Variables and functions: snake_case (lowercase with underscores)
#   user_name = "Alice"
#   total_price = 99.99
#   is_active = True
#
# Constants: UPPER_SNAKE_CASE
#   MAX_RETRIES = 3
#   PI = 3.14159
#   DATABASE_URL = "localhost:5432"
#
# Private variables: leading underscore
#   _internal_counter = 0
#
# "Dunder" (double underscore) names are reserved for Python internals:
#   __init__, __str__, __name__
# ════════════════════════════════════════════════════════════════════════════

print("=" * 70)
print("SECTION 1: VARIABLES")
print("=" * 70)

# --- Example 1.1: Creating variables ---
print("\n--- Example 1.1: Creating Variables ---")
name = "Alice"
age = 30
height = 5.7
is_student = True

print(f"name = {name}")
print(f"age = {age}")
print(f"height = {height}")
print(f"is_student = {is_student}")

# --- Example 1.2: Variables can change (reassignment) ---
print("\n--- Example 1.2: Reassignment ---")
score = 0
print(f"Initial score: {score}")
score = 10
print(f"After scoring: {score}")
score = score + 5
print(f"After bonus:   {score}")

# The old value (0, then 10) is thrown away when you reassign.
# Python's garbage collector cleans up unused values automatically.

# --- Example 1.3: Variables can change TYPE (dynamic typing) ---
print("\n--- Example 1.3: Dynamic Typing ---")
data = 42
print(f"data = {data}, type = {type(data).__name__}")
data = "now I'm a string"
print(f"data = {data}, type = {type(data).__name__}")
data = [1, 2, 3]
print(f"data = {data}, type = {type(data).__name__}")
# In Java/C, this would be illegal! The type is fixed at declaration.
# In Python, a variable can hold ANY type at any time.

# --- Example 1.4: Variable naming - valid vs invalid ---
print("\n--- Example 1.4: Valid Variable Names ---")
student_name = "Bob"        # snake_case (recommended)
_private = "hidden"         # starts with underscore (valid)
camelCase = "also valid"    # but not Pythonic
name2 = "second name"      # digits OK (just not at the start)
print(f"student_name = {student_name}")
print(f"_private = {_private}")
print(f"camelCase = {camelCase}")
print(f"name2 = {name2}")

# These would cause errors (commented out):
# 2name = "error"           # SyntaxError: starts with digit
# my-var = "error"          # SyntaxError: hyphen is minus operator
# class = "error"           # SyntaxError: 'class' is a keyword


# ════════════════════════════════════════════════════════════════════════════
#                       2. ASSIGNMENT OPERATORS
# ════════════════════════════════════════════════════════════════════════════
# The = sign in Python is the ASSIGNMENT operator. It does NOT mean
# "equals" in the mathematical sense! It means "store this value in
# this variable."
#
# REAL-WORLD ANALOGY:
# Think of = as "put this in that box."
#   x = 5  means "put 5 in the box labeled x"
# NOT "x is equal to 5" (that would be x == 5)
#
# MULTIPLE ASSIGNMENT:
# Python lets you assign multiple variables in one line:
#   a, b, c = 1, 2, 3
# This is called "tuple unpacking" (you'll learn more about tuples later).
#
# AUGMENTED ASSIGNMENT:
# Shorthand operators that combine an operation with assignment:
#   x += 5   is the same as   x = x + 5
#   x -= 3   is the same as   x = x - 3
#   x *= 2   is the same as   x = x * 2
#   x /= 4   is the same as   x = x / 4
#   x //= 3  is the same as   x = x // 3
#   x %= 2   is the same as   x = x % 2
#   x **= 3  is the same as   x = x ** 3
# ════════════════════════════════════════════════════════════════════════════

print("\n" + "=" * 70)
print("SECTION 2: ASSIGNMENT OPERATORS")
print("=" * 70)

# --- Example 2.1: Basic assignment ---
print("\n--- Example 2.1: Basic Assignment ---")
x = 10
print(f"x = {x}")

# You can reassign:
x = 20
print(f"After x = 20: x = {x}")

# --- Example 2.2: Multiple assignment ---
print("\n--- Example 2.2: Multiple Assignment ---")

# Assign multiple variables at once:
a, b, c = 1, 2, 3
print(f"a={a}, b={b}, c={c}")

# Assign same value to multiple variables:
x = y = z = 0
print(f"x={x}, y={y}, z={z}")

# Swap two variables (very Pythonic!):
first = "hello"
second = "world"
print(f"Before swap: first={first}, second={second}")
first, second = second, first
print(f"After swap:  first={first}, second={second}")
# In most languages, you'd need a temp variable. Not in Python!

# Unpack a list:
coordinates = [10, 20, 30]
x, y, z = coordinates
print(f"Unpacked: x={x}, y={y}, z={z}")

# --- Example 2.3: Augmented assignment operators ---
print("\n--- Example 2.3: Augmented Assignment ---")
score = 100
print(f"Starting score: {score}")

score += 50     # score = score + 50
print(f"After += 50:  {score}")

score -= 20     # score = score - 20
print(f"After -= 20:  {score}")

score *= 2      # score = score * 2
print(f"After *= 2:   {score}")

score //= 3     # score = score // 3
print(f"After //= 3:  {score}")

score %= 7      # score = score % 7
print(f"After %= 7:   {score}")

score **= 3     # score = score ** 3
print(f"After **= 3:  {score}")

# --- Example 2.4: Chained comparison (bonus) ---
print("\n--- Example 2.4: Chained Comparisons ---")
age = 25
# Python allows this elegant chained comparison:
if 18 <= age <= 65:
    print(f"Age {age} is between 18 and 65 (working age)")
# In most languages, you'd write: if (age >= 18 && age <= 65)


# ════════════════════════════════════════════════════════════════════════════
#                         3. INTEGERS (int)
# ════════════════════════════════════════════════════════════════════════════
# Integers are whole numbers -- numbers without a decimal point.
# They can be positive, negative, or zero.
#
# REAL-WORLD ANALOGY:
# Integers are like counting on your fingers. You can count 1, 2, 3
# items, but you can't count 2.5 items. When you count people in a
# room, apples in a basket, or floors in a building, you're using
# integers.
#
# PYTHON'S SPECIAL FEATURE: NO SIZE LIMIT!
# In most programming languages (C, Java), integers have a maximum
# size (usually 2^31 - 1 = 2,147,483,647 for a 32-bit int).
# Python integers can be ARBITRARILY LARGE. You can compute numbers
# with millions of digits if you have enough memory!
#
# INTEGER LITERALS (ways to write integers):
#   Decimal (base 10):    42, -17, 0, 1_000_000
#   Binary (base 2):      0b1010 (= 10 in decimal)
#   Octal (base 8):       0o17 (= 15 in decimal)
#   Hexadecimal (base 16): 0xFF (= 255 in decimal)
#
# UNDERSCORES FOR READABILITY:
#   Python 3.6+ lets you use underscores in number literals:
#   1_000_000 is the same as 1000000 but much easier to read.
# ════════════════════════════════════════════════════════════════════════════

print("\n" + "=" * 70)
print("SECTION 3: INTEGERS (int)")
print("=" * 70)

# --- Example 3.1: Creating integers ---
print("\n--- Example 3.1: Creating Integers ---")
positive = 42
negative = -17
zero = 0
big_number = 1_000_000  # Underscores for readability

print(f"positive = {positive} (type: {type(positive).__name__})")
print(f"negative = {negative} (type: {type(negative).__name__})")
print(f"zero = {zero} (type: {type(zero).__name__})")
print(f"big_number = {big_number} (type: {type(big_number).__name__})")

# --- Example 3.2: Integer arithmetic ---
print("\n--- Example 3.2: Integer Arithmetic ---")
a, b = 17, 5
print(f"a = {a}, b = {b}")
print(f"a + b  = {a + b}")       # Addition
print(f"a - b  = {a - b}")       # Subtraction
print(f"a * b  = {a * b}")       # Multiplication
print(f"a / b  = {a / b}")       # Division (returns FLOAT!)
print(f"a // b = {a // b}")      # Floor division (integer result)
print(f"a % b  = {a % b}")       # Modulo (remainder)
print(f"a ** b = {a ** b}")      # Exponentiation
print(f"-a     = {-a}")          # Negation
print(f"abs(-a) = {abs(-a)}")    # Absolute value

# IMPORTANT: Regular division (/) ALWAYS returns a float in Python 3!
print(f"\n10 / 2 = {10 / 2} (type: {type(10 / 2).__name__})")
print("Even when it divides evenly, / gives a float!")

# --- Example 3.3: No size limit ---
print("\n--- Example 3.3: Python's Unlimited Integers ---")
huge = 2 ** 100
print(f"2^100 = {huge}")
print(f"That's a {len(str(huge))}-digit number!")

enormous = 10 ** 50
print(f"10^50 = {enormous}")

# Try this in C or Java and you'd get an overflow error!
factorial_20 = math.factorial(20)
print(f"20! = {factorial_20}")
print(f"20! has {len(str(factorial_20))} digits")

# --- Example 3.4: Different number bases ---
print("\n--- Example 3.4: Number Bases ---")

# Binary (base 2) -- prefix 0b
binary_num = 0b1010
print(f"0b1010 (binary) = {binary_num} (decimal)")

# Octal (base 8) -- prefix 0o
octal_num = 0o17
print(f"0o17 (octal) = {octal_num} (decimal)")

# Hexadecimal (base 16) -- prefix 0x
hex_num = 0xFF
print(f"0xFF (hex) = {hex_num} (decimal)")

# Convert decimal to other bases:
num = 255
print(f"\n{num} in binary:  {bin(num)}")
print(f"{num} in octal:   {oct(num)}")
print(f"{num} in hex:     {hex(num)}")

# --- Example 3.5: int() conversion ---
print("\n--- Example 3.5: int() Conversion ---")
# From string:
print(f'int("42") = {int("42")}')
print(f'int("-17") = {int("-17")}')

# From float (truncates, does NOT round!):
print(f"int(3.7) = {int(3.7)}")    # Truncates to 3, not rounds to 4
print(f"int(-3.7) = {int(-3.7)}")  # Truncates to -3

# From other bases:
print(f'int("1010", 2) = {int("1010", 2)}')   # Binary to decimal
print(f'int("FF", 16) = {int("FF", 16)}')     # Hex to decimal

# From boolean:
print(f"int(True) = {int(True)}")    # 1
print(f"int(False) = {int(False)}")  # 0

# These would FAIL:
# int("hello")    # ValueError
# int("3.14")     # ValueError (can't go string-float to int directly)
# int("")          # ValueError


# ════════════════════════════════════════════════════════════════════════════
#                          4. FLOATS (float)
# ════════════════════════════════════════════════════════════════════════════
# Floats (floating-point numbers) represent decimal numbers.
# They're called "floating point" because the decimal point can "float"
# to different positions (e.g., 3.14, 314.0, 0.0314).
#
# REAL-WORLD ANALOGY:
# Integers are like counting whole apples (1, 2, 3 apples).
# Floats are like measuring weight on a scale (72.5 kg, 3.14159 meters).
# Whenever you need precision beyond whole numbers, you use floats.
#
# IMPORTANT WARNING: FLOATING POINT IMPRECISION
# -----------------------------------------------
# Computers store numbers in binary (base 2). Some decimal fractions
# (like 0.1) CANNOT be represented exactly in binary, just like 1/3
# cannot be written exactly in decimal (0.333333... forever).
#
# This means: 0.1 + 0.2 != 0.3 in Python (and most languages!)
# It actually equals 0.30000000000000004
#
# This is NOT a Python bug -- it's a fundamental limitation of how
# computers store floating-point numbers (IEEE 754 standard).
#
# SCIENTIFIC NOTATION:
#   1.5e3  = 1.5 * 10^3 = 1500.0
#   2.5e-4 = 2.5 * 10^-4 = 0.00025
# ════════════════════════════════════════════════════════════════════════════

print("\n" + "=" * 70)
print("SECTION 4: FLOATS (float)")
print("=" * 70)

# --- Example 4.1: Creating floats ---
print("\n--- Example 4.1: Creating Floats ---")
pi = 3.14159
temperature = -40.0
tiny = 0.001

print(f"pi = {pi} (type: {type(pi).__name__})")
print(f"temperature = {temperature}")
print(f"tiny = {tiny}")

# A number with a decimal point is ALWAYS a float:
whole_float = 10.0
print(f"10.0 is type: {type(whole_float).__name__} (not int!)")

# --- Example 4.2: Scientific notation ---
print("\n--- Example 4.2: Scientific Notation ---")
speed_of_light = 3e8        # 3 * 10^8 = 300,000,000
planck_constant = 6.626e-34  # Very tiny number
avogadro = 6.022e23         # Very large number

print(f"Speed of light: {speed_of_light}")
print(f"Planck's constant: {planck_constant}")
print(f"Avogadro's number: {avogadro}")

# --- Example 4.3: Floating point imprecision ---
print("\n--- Example 4.3: Floating Point Imprecision (IMPORTANT!) ---")
result = 0.1 + 0.2
print(f"0.1 + 0.2 = {result}")
print(f"0.1 + 0.2 == 0.3? {result == 0.3}")   # False!
print(f"Actual value: {result:.20f}")           # Show 20 decimal places

# More examples of imprecision:
print(f"\n0.1 + 0.1 + 0.1 = {0.1 + 0.1 + 0.1}")
print(f"0.1 * 3 = {0.1 * 3}")
print(f"1.2 - 1.0 = {1.2 - 1.0}")

# HOW TO HANDLE THIS:
# Method 1: Round to a reasonable number of decimal places
print(f"\nFix 1 - round(): round(0.1 + 0.2, 1) = {round(0.1 + 0.2, 1)}")

# Method 2: Compare with a tolerance (epsilon)
epsilon = 1e-9
a_val = 0.1 + 0.2
b_val = 0.3
close_enough = abs(a_val - b_val) < epsilon
print(f"Fix 2 - epsilon: abs(diff) < 1e-9? {close_enough}")

# Method 3: Use math.isclose()
print(f"Fix 3 - isclose: math.isclose(0.1+0.2, 0.3) ="
      f" {math.isclose(0.1 + 0.2, 0.3)}")

# Method 4: Use the decimal module for exact decimal arithmetic
d1 = decimal.Decimal("0.1")
d2 = decimal.Decimal("0.2")
d3 = decimal.Decimal("0.3")
print(f"Fix 4 - Decimal: Decimal('0.1') + Decimal('0.2') = {d1 + d2}")
print(f"  Decimal('0.1') + Decimal('0.2') == Decimal('0.3')?"
      f" {d1 + d2 == d3}")

# --- Example 4.4: Special float values ---
print("\n--- Example 4.4: Special Float Values ---")
positive_inf = float("inf")
negative_inf = float("-inf")
not_a_number = float("nan")

print(f"float('inf') = {positive_inf}")
print(f"float('-inf') = {negative_inf}")
print(f"float('nan') = {not_a_number}")
print(f"inf > 999999999? {positive_inf > 999999999}")
print(f"nan == nan? {not_a_number == not_a_number}")  # False! NaN != NaN

# --- Example 4.5: float() conversion ---
print("\n--- Example 4.5: float() Conversion ---")
print(f'float("3.14") = {float("3.14")}')
print(f"float(42) = {float(42)}")
print(f"float(True) = {float(True)}")
print(f"float(False) = {float(False)}")
print(f'float("1e3") = {float("1e3")}')

# These would FAIL:
# float("hello")   # ValueError
# float("")         # ValueError


# ════════════════════════════════════════════════════════════════════════════
#                         5. STRINGS (str)
# ════════════════════════════════════════════════════════════════════════════
# Strings are sequences of characters (text). They are one of the most
# commonly used data types in programming.
#
# REAL-WORLD ANALOGY:
# A string is like a necklace made of letter beads. Each bead is one
# character. The beads are strung together in order, and you can
# look at any individual bead by its position (index).
#
# "HELLO" is like: [H] -> [E] -> [L] -> [L] -> [O]
#                    0      1      2      3      4
#
# CREATING STRINGS:
# Strings can be created with single quotes, double quotes, or triple
# quotes. All of these are equivalent:
#   'hello'           single quotes
#   "hello"           double quotes
#   '''hello'''       triple single quotes (can span multiple lines)
#   """hello"""       triple double quotes (can span multiple lines)
#
# ESCAPE CHARACTERS:
# Special characters that start with a backslash (\):
#   \n    newline (go to next line)
#   \t    tab (horizontal indent)
#   \\    literal backslash
#   \'    literal single quote
#   \"    literal double quote
#   \0    null character
#
# RAW STRINGS:
# Prefix with r to treat backslashes as literal characters:
#   r"C:\new\folder"   the \n is NOT a newline, it's literal \n
# ════════════════════════════════════════════════════════════════════════════

print("\n" + "=" * 70)
print("SECTION 5: STRINGS (str)")
print("=" * 70)

# --- Example 5.1: Creating strings ---
print("\n--- Example 5.1: Creating Strings ---")
single = 'Hello with single quotes'
double = "Hello with double quotes"
triple_single = '''This can
span multiple
lines'''
triple_double = """This also
spans multiple
lines"""

print(single)
print(double)
print(f"Triple single: {repr(triple_single)}")
print(f"Triple double: {repr(triple_double)}")

# When to use which?
print("\nChoosing quote style:")
has_apostrophe = "It's easy to include apostrophes in double quotes"
has_double_quote = 'She said "hello" using single quotes outside'
print(has_apostrophe)
print(has_double_quote)

# --- Example 5.2: Escape characters ---
print("\n--- Example 5.2: Escape Characters ---")
print("Newline: Line 1\nLine 2")
print("Tab: Column1\tColumn2\tColumn3")
print("Backslash: C:\\Users\\Documents")
print("Quote inside string: He said \"wow!\"")
print("Single quote: It\'s working")
print("Unicode: \u2764 \u2605 \u266B")  # Heart, Star, Music note

# --- Example 5.3: Raw strings ---
print("\n--- Example 5.3: Raw Strings ---")
# Normal string: \n becomes a newline
normal = "C:\new\folder"
print(f"Normal string: {normal}")

# Raw string: \n stays as literal \n
raw = r"C:\new\folder"
print(f"Raw string: {raw}")

# Raw strings are especially useful for:
# 1. Windows file paths
# 2. Regular expressions (regex)
regex_pattern = r"\d{3}-\d{4}"
print(f"Regex pattern: {regex_pattern}")

# --- Example 5.4: String operations ---
print("\n--- Example 5.4: String Operations ---")
first = "Hello"
last = "World"

# Concatenation (+)
combined = first + " " + last
print(f"Concatenation: {combined}")

# Repetition (*)
line = "-" * 30
print(f"Repetition: {line}")

# Length
print(f"Length of '{combined}': {len(combined)}")

# Indexing (0-based!)
word = "Python"
print(f"\nIndexing '{word}':")
print(f"  word[0] = '{word[0]}'  (first character)")
print(f"  word[1] = '{word[1]}'  (second character)")
print(f"  word[-1] = '{word[-1]}'  (last character)")
print(f"  word[-2] = '{word[-2]}'  (second to last)")

# Slicing
print(f"\nSlicing '{word}':")
print(f"  word[0:3] = '{word[0:3]}'  (first 3 chars)")
print(f"  word[2:] = '{word[2:]}'  (from index 2 to end)")
print(f"  word[:3] = '{word[:3]}'  (from start to index 3)")
print(f"  word[::-1] = '{word[::-1]}'  (reversed!)")

# --- Example 5.5: f-strings (formatted string literals) ---
print("\n--- Example 5.5: f-strings (Python 3.6+) ---")
name = "Alice"
age = 30
gpa = 3.875

print(f"Name: {name}")
print(f"Age: {age}")
print(f"GPA: {gpa:.2f}")           # 2 decimal places
print(f"In 5 years: {age + 5}")    # Expressions inside {}
print(f"{'Centered':^20}")         # Center with padding
print(f"{'Left':<20}|")            # Left-aligned
print(f"{'Right':>20}")            # Right-aligned
print(f"Binary of 255: {255:08b}")  # Binary with leading zeros

# --- Example 5.6: str() conversion ---
print("\n--- Example 5.6: str() Conversion ---")
print(f"str(42) = '{str(42)}'")
print(f"str(3.14) = '{str(3.14)}'")
print(f"str(True) = '{str(True)}'")
print(f"str(None) = '{str(None)}'")
print(f"str([1,2,3]) = '{str([1, 2, 3])}'")


# ════════════════════════════════════════════════════════════════════════════
#                       6. BOOLEANS (bool)
# ════════════════════════════════════════════════════════════════════════════
# Booleans represent one of two values: True or False.
# Named after George Boole, a mathematician who developed Boolean algebra.
#
# REAL-WORLD ANALOGY:
# Booleans are like a light switch -- it's either ON (True) or OFF (False).
# There's no "maybe" or "halfway." Every yes/no question has a Boolean
# answer: "Is it raining?" True or False. "Are you logged in?" True or
# False.
#
# TRUTHY AND FALSY VALUES:
# In Python, EVERY value can be treated as a Boolean. Values that act
# like False are called "falsy." Everything else is "truthy."
#
# FALSY values (act like False):
#   False, 0, 0.0, 0j (complex zero)
#   "" (empty string)
#   [] (empty list), () (empty tuple), {} (empty dict), set()
#   None
#   Objects with __bool__() returning False or __len__() returning 0
#
# TRUTHY values (act like True):
#   Everything else! Any non-zero number, any non-empty collection,
#   any non-None object.
# ════════════════════════════════════════════════════════════════════════════

print("\n" + "=" * 70)
print("SECTION 6: BOOLEANS (bool)")
print("=" * 70)

# --- Example 6.1: Creating booleans ---
print("\n--- Example 6.1: Creating Booleans ---")
is_sunny = True
is_raining = False
print(f"is_sunny = {is_sunny} (type: {type(is_sunny).__name__})")
print(f"is_raining = {is_raining} (type: {type(is_raining).__name__})")

# Booleans from comparisons:
print(f"\n5 > 3 = {5 > 3}")       # True
print(f"5 < 3 = {5 < 3}")        # False
print(f"5 == 5 = {5 == 5}")      # True
print(f"5 != 5 = {5 != 5}")      # False
print(f"'a' < 'b' = {'a' < 'b'}")  # True (alphabetical order)

# --- Example 6.2: Boolean operators ---
print("\n--- Example 6.2: Boolean Operators (and, or, not) ---")
a_bool = True
b_bool = False

print(f"True and True = {True and True}")
print(f"True and False = {True and False}")
print(f"True or False = {True or False}")
print(f"False or False = {False or False}")
print(f"not True = {not True}")
print(f"not False = {not False}")

# Practical example:
age = 25
has_license = True
can_drive = age >= 16 and has_license
print(f"\nAge={age}, has_license={has_license}")
print(f"Can drive? {can_drive}")

# --- Example 6.3: Truthy and falsy values ---
print("\n--- Example 6.3: Truthy and Falsy Values ---")
falsy_values = [False, 0, 0.0, "", [], (), {}, set(), None]
print("Falsy values (evaluate to False):")
for val in falsy_values:
    print(f"  bool({str(val):>10}) = {bool(val)}")

truthy_values = [True, 1, -1, 3.14, "hello", [1], (1,), {"a": 1}]
print("\nTruthy values (evaluate to True):")
for val in truthy_values:
    print(f"  bool({str(val):>12}) = {bool(val)}")

# --- Example 6.4: Booleans are integers! ---
print("\n--- Example 6.4: Booleans ARE Integers ---")
# In Python, bool is a SUBCLASS of int!
# True == 1 and False == 0
print(f"True + True = {True + True}")     # 2
print(f"True * 10 = {True * 10}")         # 10
print(f"False + 5 = {False + 5}")         # 5
print(f"isinstance(True, int) = {isinstance(True, int)}")

# Useful trick: count True values in a list
scores = [85, 92, 67, 45, 78, 91, 88]
passed = sum(score >= 70 for score in scores)
print(f"\nScores: {scores}")
print(f"Students who passed (>= 70): {passed}")

# --- Example 6.5: bool() conversion ---
print("\n--- Example 6.5: bool() Conversion ---")
print(f"bool(1) = {bool(1)}")
print(f"bool(0) = {bool(0)}")
print(f'bool("text") = {bool("text")}')
print(f'bool("") = {bool("")}')
print(f"bool([1,2]) = {bool([1, 2])}")
print(f"bool([]) = {bool([])}")
print(f"bool(None) = {bool(None)}")


# ════════════════════════════════════════════════════════════════════════════
#                       7. NONETYPE (None)
# ════════════════════════════════════════════════════════════════════════════
# None is Python's way of saying "nothing" or "no value."
# It is its own type: NoneType. There is only ONE None object in Python.
#
# REAL-WORLD ANALOGY:
# Think of None like an empty parking spot. The spot EXISTS (the variable
# is defined), but nothing is parked there (no value). This is different
# from the spot not existing at all (variable not defined = NameError).
#
# WHEN TO USE None:
# - Default return value for functions that don't explicitly return
# - Placeholder for "not yet assigned" or "no value"
# - Sentinel value in algorithms
# - Optional function parameters
#
# IMPORTANT: Always use "is None" or "is not None" (not == None)
# ════════════════════════════════════════════════════════════════════════════

print("\n" + "=" * 70)
print("SECTION 7: NONETYPE (None)")
print("=" * 70)

# --- Example 7.1: What is None? ---
print("\n--- Example 7.1: What is None? ---")
result = None
print(f"result = {result}")
print(f"type(None) = {type(None)}")
print(f"result is None? {result is None}")

# --- Example 7.2: Functions return None by default ---
print("\n--- Example 7.2: Functions Return None by Default ---")


def greet(name):
    print(f"Hello, {name}!")
    # No return statement = returns None


return_value = greet("Alice")
print(f"greet() returned: {return_value}")
print(f"Type: {type(return_value)}")

# --- Example 7.3: None as a placeholder ---
print("\n--- Example 7.3: None as Placeholder ---")

# Initialize variables that will be set later:
user_input = None
database_connection = None
error_message = None

print(f"user_input = {user_input}")
print(f"database_connection = {database_connection}")

# Check before using:
if user_input is None:
    print("No user input received yet.")

if database_connection is not None:
    print("Connected!")
else:
    print("Not connected to database.")

# --- Example 7.4: None is falsy ---
print("\n--- Example 7.4: None is Falsy ---")
value = None
if not value:
    print(f"'{value}' is falsy")
# But be careful! 0, "", and [] are ALSO falsy.
# Use "is None" when you specifically want to check for None:
if value is None:
    print("This specifically checks for None (preferred)")


# ════════════════════════════════════════════════════════════════════════════
#                   8. TYPE CHECKING: type() and isinstance()
# ════════════════════════════════════════════════════════════════════════════
# Python provides two main ways to check the type of a value:
#
# type(x) -- returns the EXACT type of x
# isinstance(x, SomeType) -- returns True if x is that type OR a subclass
#
# REAL-WORLD ANALOGY:
# type() is like asking "What EXACT breed is that dog?" (Golden Retriever)
# isinstance() is like asking "Is that a dog?" (Yes, Golden Retrievers
# ARE dogs. It's a broader check.)
#
# For most purposes, isinstance() is preferred because it handles
# inheritance properly. But type() is fine for simple checks.
# ════════════════════════════════════════════════════════════════════════════

print("\n" + "=" * 70)
print("SECTION 8: TYPE CHECKING")
print("=" * 70)

# --- Example 8.1: type() ---
print("\n--- Example 8.1: type() ---")
values = [42, 3.14, "hello", True, None, [1, 2], (1, 2), {"a": 1}]
for val in values:
    print(f"  type({str(val):>12}) = {type(val).__name__}")

# --- Example 8.2: isinstance() ---
print("\n--- Example 8.2: isinstance() ---")
x = 42
print(f"x = {x}")
print(f"isinstance(x, int) = {isinstance(x, int)}")
print(f"isinstance(x, float) = {isinstance(x, float)}")
print(f"isinstance(x, (int, float)) = {isinstance(x, (int, float))}")

# Remember: bool is a SUBCLASS of int!
print(f"\ntype(True) is int? {type(True) is int}")              # False
print(f"isinstance(True, int)? {isinstance(True, int)}")       # True!
print("isinstance() checks inheritance, type() checks exact type.")

# --- Example 8.3: Practical type checking ---
print("\n--- Example 8.3: Practical Use ---")


def describe_value(val):
    """Describe the type of a value in plain English."""
    if isinstance(val, bool):        # Check bool BEFORE int!
        return "a boolean"
    elif isinstance(val, int):
        return "an integer"
    elif isinstance(val, float):
        return "a float"
    elif isinstance(val, str):
        return "a string"
    elif val is None:
        return "None (no value)"
    else:
        return f"a {type(val).__name__}"


test_values = [42, 3.14, "hello", True, None, [1, 2, 3]]
for val in test_values:
    print(f"  {str(val):>12} is {describe_value(val)}")


# ════════════════════════════════════════════════════════════════════════════
#                       9. TYPE CONVERSION (Casting)
# ════════════════════════════════════════════════════════════════════════════
# Type conversion (also called "casting") means changing a value from
# one type to another. Python provides built-in functions for this:
#   int()   - converts to integer
#   float() - converts to float
#   str()   - converts to string
#   bool()  - converts to boolean
#
# REAL-WORLD ANALOGY:
# Type conversion is like currency exchange. You can convert 100 USD to
# Euros, but you can't convert a sandwich to Euros. Similarly, you can
# convert "42" (string) to 42 (int), but you can't convert "hello" to
# an int.
#
# IMPLICIT vs EXPLICIT CONVERSION:
# Implicit (automatic): Python does it for you in some cases
#   3 + 2.5  ->  Python converts 3 (int) to 3.0 (float) automatically
# Explicit (manual): You call the conversion function
#   int("42")  ->  You tell Python to convert the string to an int
# ════════════════════════════════════════════════════════════════════════════

print("\n" + "=" * 70)
print("SECTION 9: TYPE CONVERSION")
print("=" * 70)

# --- Example 9.1: int() conversions ---
print("\n--- Example 9.1: Converting TO int ---")
conversions_int = [
    ('int("42")', int("42")),
    ('int("  42  ")', int("  42  ")),       # Strips whitespace
    ('int(3.99)', int(3.99)),               # Truncates!
    ('int(-3.99)', int(-3.99)),             # Truncates toward zero
    ('int(True)', int(True)),               # 1
    ('int(False)', int(False)),             # 0
    ('int("0b1010", 0)', int("0b1010", 0)),  # Auto-detect base
]
for expr, result in conversions_int:
    print(f"  {expr:<25} = {result}")

print("\n  CANNOT convert:")
print('  int("hello")     -> ValueError')
print('  int("3.14")      -> ValueError (use int(float("3.14")))')
print('  int("")           -> ValueError')
print("  int(None)         -> TypeError")

# --- Example 9.2: float() conversions ---
print("\n--- Example 9.2: Converting TO float ---")
conversions_float = [
    ('float("3.14")', float("3.14")),
    ('float("42")', float("42")),
    ('float(42)', float(42)),
    ('float(True)', float(True)),
    ('float("1.5e3")', float("1.5e3")),
    ('float("inf")', float("inf")),
    ('float("-inf")', float("-inf")),
]
for expr, result in conversions_float:
    print(f"  {expr:<25} = {result}")

# --- Example 9.3: str() conversions ---
print("\n--- Example 9.3: Converting TO str ---")
conversions_str = [
    ('str(42)', str(42)),
    ('str(3.14)', str(3.14)),
    ('str(True)', str(True)),
    ('str(None)', str(None)),
    ('str([1,2,3])', str([1, 2, 3])),
]
for expr, result in conversions_str:
    print(f"  {expr:<25} = '{result}'")
print("  str() can convert ANYTHING to a string!")

# --- Example 9.4: Implicit conversion ---
print("\n--- Example 9.4: Implicit (Automatic) Conversion ---")
# int + float -> float
result = 3 + 2.5
print(f"3 + 2.5 = {result} (type: {type(result).__name__})")

# bool + int -> int
result = True + 10
print(f"True + 10 = {result} (type: {type(result).__name__})")

# bool + float -> float
result = False + 3.14
print(f"False + 3.14 = {result} (type: {type(result).__name__})")

# But string + int does NOT auto-convert:
print("\n'hello' + 42 -> TypeError! Must do 'hello' + str(42)")

# --- Example 9.5: Common conversion patterns ---
print("\n--- Example 9.5: Real-World Conversion Patterns ---")

# Pattern 1: User input is always a string
user_input = "25"  # Simulating input()
user_age = int(user_input)
print(f"User typed '{user_input}', converted to int: {user_age}")

# Pattern 2: Building strings from numbers
price = 19.99
quantity = 3
message = "Total: $" + str(price * quantity)
print(message)

# Pattern 3: f-strings handle conversion automatically
print(f"Total: ${price * quantity:.2f} (f-string is easier!)")

# Pattern 4: Safe conversion with try/except


def safe_int(value, default=0):
    """Convert to int safely, return default on failure."""
    try:
        return int(value)
    except (ValueError, TypeError):
        return default


print(f"\nsafe_int('42') = {safe_int('42')}")
print(f"safe_int('abc') = {safe_int('abc')}")
print(f"safe_int(None) = {safe_int(None)}")
print(f"safe_int('abc', -1) = {safe_int('abc', -1)}")


# ════════════════════════════════════════════════════════════════════════════
#                     10. DYNAMIC TYPING
# ════════════════════════════════════════════════════════════════════════════
# Python is a DYNAMICALLY TYPED language. This means:
# 1. You don't declare variable types (no "int x = 5;")
# 2. A variable can change its type at any time
# 3. Type checking happens at RUNTIME (when code runs), not before
#
# STATICALLY TYPED (Java, C, C++):
#   int x = 5;       // x can ONLY hold integers
#   x = "hello";     // COMPILE ERROR! Can't put a string in an int
#
# DYNAMICALLY TYPED (Python, JavaScript, Ruby):
#   x = 5            # x holds an integer
#   x = "hello"      # Now x holds a string. No error!
#
# REAL-WORLD ANALOGY:
# Static typing is like having labeled drawers: the "socks drawer" can
# ONLY hold socks. Dynamic typing is like having a backpack: you can
# put anything in it -- a book, a sandwich, a laptop -- whatever you
# need at the moment.
#
# PROS OF DYNAMIC TYPING:
#   + Faster to write code (less boilerplate)
#   + More flexible
#   + Easier for beginners
#
# CONS OF DYNAMIC TYPING:
#   - Bugs may hide until runtime
#   - Harder to understand large codebases
#   - IDE auto-completion is less precise
#
# TYPE HINTS (Python 3.5+):
# Python supports optional type hints that don't enforce types but
# help documentation and IDE tools:
#   def greet(name: str) -> str:
#       return f"Hello, {name}"
# ════════════════════════════════════════════════════════════════════════════

print("\n" + "=" * 70)
print("SECTION 10: DYNAMIC TYPING")
print("=" * 70)

# --- Example 10.1: Variable type can change ---
print("\n--- Example 10.1: Variables Can Change Type ---")
x = 42
print(f"x = {x}, type = {type(x).__name__}")

x = "now a string"
print(f"x = {x}, type = {type(x).__name__}")

x = [1, 2, 3]
print(f"x = {x}, type = {type(x).__name__}")

x = True
print(f"x = {x}, type = {type(x).__name__}")

# --- Example 10.2: Type hints (optional documentation) ---
print("\n--- Example 10.2: Type Hints ---")


def add_numbers(a: int, b: int) -> int:
    """Add two numbers and return the result."""
    return a + b


# Type hints are just HINTS -- Python doesn't enforce them:
result = add_numbers(3, 4)
print(f"add_numbers(3, 4) = {result}")

# This "works" even though we said the function takes ints:
result = add_numbers("hello", " world")
print(f'add_numbers("hello", " world") = {result}')
print("Type hints are documentation, not enforcement!")


# ════════════════════════════════════════════════════════════════════════════
#                   11. CONSTANTS CONVENTION
# ════════════════════════════════════════════════════════════════════════════
# Python does NOT have true constants (values that cannot be changed).
# By CONVENTION, we use UPPER_SNAKE_CASE to indicate a value should
# not be modified. But Python won't stop you from changing it.
#
# REAL-WORLD ANALOGY:
# Constants are like the "Do Not Touch" sign in a museum. Nothing
# physically prevents you from touching the exhibit, but the sign
# tells everyone that you SHOULDN'T. In Python, UPPER_CASE is your
# "Do Not Touch" sign.
#
# In other languages:
#   Java:   final int MAX_SIZE = 100;    (compiler enforces it)
#   C:      const int MAX_SIZE = 100;    (compiler enforces it)
#   Python: MAX_SIZE = 100               (just a convention)
# ════════════════════════════════════════════════════════════════════════════

print("\n" + "=" * 70)
print("SECTION 11: CONSTANTS")
print("=" * 70)

# --- Example 11.1: Constants by convention ---
print("\n--- Example 11.1: Constants (UPPER_CASE) ---")

# These should NOT be changed after definition:
PI = 3.14159265358979
MAX_CONNECTIONS = 100
DATABASE_URL = "postgresql://localhost:5432/mydb"
GRAVITY = 9.81  # m/s^2
SPEED_OF_LIGHT = 299_792_458  # m/s

print(f"PI = {PI}")
print(f"MAX_CONNECTIONS = {MAX_CONNECTIONS}")
print(f"DATABASE_URL = {DATABASE_URL}")
print(f"GRAVITY = {GRAVITY}")
print(f"SPEED_OF_LIGHT = {SPEED_OF_LIGHT:,}")

# Python WON'T stop you from changing them:
# PI = 3  # This would "work" but is a BAD practice

# --- Example 11.2: Using constants in calculations ---
print("\n--- Example 11.2: Using Constants ---")
radius = 5
circumference = 2 * PI * radius
area = PI * radius ** 2
print(f"Circle with radius {radius}:")
print(f"  Circumference = 2 * PI * {radius} = {circumference:.2f}")
print(f"  Area = PI * {radius}^2 = {area:.2f}")

# For science:
mass = 10  # kg
weight = mass * GRAVITY
print(f"\nObject of {mass} kg on Earth:")
print(f"  Weight = {mass} * {GRAVITY} = {weight} N")


# ════════════════════════════════════════════════════════════════════════════
#                   12. id() AND MEMORY
# ════════════════════════════════════════════════════════════════════════════
# Every object in Python has a unique identity (memory address).
# The id() function returns this identity as an integer.
#
# REAL-WORLD ANALOGY:
# Think of id() like a house address. Two different people (variables)
# can live at the same address (point to the same object). If you
# change one variable, it might move to a new address, but the other
# variable stays at the old one.
#
# The "is" keyword checks if two variables point to the SAME object
# (same id), while "==" checks if they have the same VALUE.
#
# PYTHON'S OPTIMIZATION (Integer Caching):
# Python pre-creates integer objects for -5 to 256. So if you write
# a = 256; b = 256, both a and b point to the SAME object.
# But a = 257; b = 257 might create TWO different objects!
# (This is an implementation detail of CPython, not guaranteed.)
# ════════════════════════════════════════════════════════════════════════════

print("\n" + "=" * 70)
print("SECTION 12: id() AND MEMORY")
print("=" * 70)

# --- Example 12.1: id() shows memory address ---
print("\n--- Example 12.1: id() Function ---")
x = 42
print(f"x = {x}, id(x) = {id(x)}")

y = 42
print(f"y = {y}, id(y) = {id(y)}")
print(f"x is y? {x is y}")
print("Same id because Python caches small integers (-5 to 256)!")

# --- Example 12.2: Reassignment creates new references ---
print("\n--- Example 12.2: Reassignment ---")
a = [1, 2, 3]
print(f"a = {a}, id(a) = {id(a)}")

b = a  # b points to the SAME list object!
print(f"b = {b}, id(b) = {id(b)}")
print(f"a is b? {a is b}")   # True -- same object!

# Modifying through b also affects a:
b.append(4)
print("\nAfter b.append(4):")
print(f"a = {a}")   # a is also changed because a and b are the SAME list
print(f"b = {b}")

# To make an independent copy:
c = a.copy()  # or c = a[:]  or c = list(a)
print("\nc = a.copy()")
print(f"c = {c}, id(c) = {id(c)}")
print(f"a is c? {a is c}")  # False -- different objects!

# --- Example 12.3: == vs is ---
print("\n--- Example 12.3: '==' vs 'is' ---")
list1 = [1, 2, 3]
list2 = [1, 2, 3]
print(f"list1 = {list1}")
print(f"list2 = {list2}")
print(f"list1 == list2? {list1 == list2}")  # True (same values)
print(f"list1 is list2? {list1 is list2}")  # False (different objects!)
print()
print("== checks VALUE equality (do they contain the same data?)")
print("is checks IDENTITY equality (are they the exact same object?)")

# --- Example 12.4: Integer caching ---
print("\n--- Example 12.4: Integer Caching ---")
# Small integers are cached:
a = 100
b = 100
print(f"a = 100, b = 100: a is b? {a is b}")   # True (cached)

# Large integers may not be:
a = 1000
b = 1000
print(f"a = 1000, b = 1000: a is b? {a is b}")  # May be True or False
print("(Implementation detail -- don't rely on this!)")


# ════════════════════════════════════════════════════════════════════════════
#                 13. MUTABLE vs IMMUTABLE (Introduction)
# ════════════════════════════════════════════════════════════════════════════
# Python objects are either MUTABLE (can be changed after creation) or
# IMMUTABLE (cannot be changed after creation).
#
# IMMUTABLE types: int, float, str, bool, tuple, frozenset, NoneType
# MUTABLE types: list, dict, set, bytearray, custom objects
#
# REAL-WORLD ANALOGY:
# Immutable = a printed book. You can't change the words on the page.
#   To "change" it, you'd have to print a whole new book.
# Mutable = a whiteboard. You can erase and rewrite freely.
#
# WHY DOES THIS MATTER?
# 1. Immutable objects are safe to share (no surprises from changes)
# 2. Immutable objects can be dictionary keys; mutable objects cannot
# 3. Understanding this prevents subtle bugs when passing objects
#    to functions
#
# This topic is covered in depth in later lessons about lists, dicts,
# and functions. For now, just know the distinction exists.
# ════════════════════════════════════════════════════════════════════════════

print("\n" + "=" * 70)
print("SECTION 13: MUTABLE vs IMMUTABLE (Preview)")
print("=" * 70)

# --- Example 13.1: Immutable (strings) ---
print("\n--- Example 13.1: Strings are Immutable ---")
text = "Hello"
print(f"text = '{text}', id = {id(text)}")

# You CANNOT change a character in place:
# text[0] = "h"  # TypeError: 'str' does not support item assignment

# You CREATE a new string instead:
text = "h" + text[1:]
print(f"After 'change': text = '{text}', id = {id(text)}")
print("Notice the id changed -- it's a completely new string object!")

# --- Example 13.2: Mutable (lists) ---
print("\n--- Example 13.2: Lists are Mutable ---")
my_list = [1, 2, 3]
print(f"my_list = {my_list}, id = {id(my_list)}")

my_list.append(4)
print(f"After append(4): {my_list}, id = {id(my_list)}")
print("Same id! The list object was modified in place.")

my_list[0] = 99
print(f"After [0]=99: {my_list}, id = {id(my_list)}")
print("Still the same id -- the list can be changed without creating new.")

# --- Example 13.3: Summary table ---
print("\n--- Mutability Summary ---")
print(f"{'Type':<15} {'Mutable?':<12} {'Example'}")
print("-" * 50)
types_info = [
    ("int", "No", "42"),
    ("float", "No", "3.14"),
    ("str", "No", "'hello'"),
    ("bool", "No", "True"),
    ("tuple", "No", "(1, 2, 3)"),
    ("list", "Yes", "[1, 2, 3]"),
    ("dict", "Yes", "{'a': 1}"),
    ("set", "Yes", "{1, 2, 3}"),
    ("NoneType", "No", "None"),
]
for type_name, mutable, example in types_info:
    print(f"{type_name:<15} {mutable:<12} {example}")


# ════════════════════════════════════════════════════════════════════════════
#                     14. COMMON MISTAKES
# ════════════════════════════════════════════════════════════════════════════
# Every beginner makes these mistakes. Let's learn about them now so
# you can recognize and fix them quickly!
#
# REAL-WORLD ANALOGY:
# These are like common spelling mistakes in English -- everyone makes
# them at first, but once you know about them, you catch them quickly.
# ════════════════════════════════════════════════════════════════════════════

print("\n" + "=" * 70)
print("SECTION 14: COMMON MISTAKES")
print("=" * 70)

# --- Mistake 1: Forgetting quotes on strings ---
print("\n--- Mistake 1: Forgetting Quotes ---")
# name = Alice       # NameError! Python thinks Alice is a variable
name = "Alice"       # Correct: quotes make it a string
print(f"Correct: name = \"{name}\"")
print("Without quotes, Python looks for a VARIABLE named Alice.")

# --- Mistake 2: = vs == ---
print("\n--- Mistake 2: = vs == ---")
x = 10
print("x = 10    -> Assignment (puts 10 into x)")
print(f"x == 10   -> Comparison (is x equal to 10?) Answer: {x == 10}")
print("Common bug: using = in an if statement instead of ==")
print("  if x = 10:   -> SyntaxError!")
print("  if x == 10:  -> Correct!")

# --- Mistake 3: Case sensitivity ---
print("\n--- Mistake 3: Case Sensitivity ---")
my_name = "Alice"
# print(My_Name)     # NameError! Python is case-sensitive
print(f"my_name works: {my_name}")
print("my_Name, My_name, MY_NAME are all DIFFERENT variables!")

# --- Mistake 4: Off-by-one errors with indexing ---
print("\n--- Mistake 4: Off-by-One Errors ---")
fruits = ["apple", "banana", "cherry"]
print(f"fruits = {fruits}")
print(f"fruits[0] = '{fruits[0]}'  (first item is index 0, not 1!)")
print(f"fruits[2] = '{fruits[2]}'  (last item is index 2, not 3!)")
print(f"len(fruits) = {len(fruits)}, but max index = {len(fruits) - 1}")

# --- Mistake 5: Modifying while iterating ---
print("\n--- Mistake 5: String + Number Concatenation ---")
age = 25
# message = "I am " + age + " years old"   # TypeError!
# Fix 1: Convert to string
message = "I am " + str(age) + " years old"
print(f"Fix 1 (str()): {message}")

# Fix 2: Use f-string (preferred)
message = f"I am {age} years old"
print(f"Fix 2 (f-string): {message}")

# --- Mistake 6: Integer division surprise ---
print("\n--- Mistake 6: Division Returns Float ---")
result = 10 / 2
print(f"10 / 2 = {result} (type: {type(result).__name__})")
print("Even when division is 'even', / returns a float!")
print(f"Use // for integer result: 10 // 2 = {10 // 2}")

# --- Mistake 7: Mutable default arguments ---
print("\n--- Mistake 7: Comparing with None ---")
x = None
print(f"x == None:  {x == None}")   # Works but bad practice  # noqa: E711
print(f"x is None:  {x is None}")   # Correct way!
print("Always use 'is None' or 'is not None' (PEP 8 rule)")


# ╔═══════════════════════════════════════════════════════════════════════════╗
# ║                         EXERCISES                                       ║
# ╚═══════════════════════════════════════════════════════════════════════════╝


# ╔═══════════════════════════════════════════════════════════════════════════╗
# ║ EXERCISE 1 - Type Explorer                                             ║
# ║                                                                         ║
# ║ Create one variable of each type: int, float, str, bool, NoneType.     ║
# ║ For each, print:                                                        ║
# ║   1. The variable name and value                                        ║
# ║   2. Its type (using type())                                            ║
# ║   3. Its id (using id())                                                ║
# ║   4. Its boolean value (using bool())                                   ║
# ║                                                                         ║
# ║ Format as a nice table.                                                 ║
# ╚═══════════════════════════════════════════════════════════════════════════╝

print("\n" + "=" * 70)
print("EXERCISE 1 SOLUTION")
print("=" * 70)

my_int = 42
my_float = 3.14
my_str = "hello"
my_bool = True
my_none = None

variables = [
    ("my_int", my_int),
    ("my_float", my_float),
    ("my_str", my_str),
    ("my_bool", my_bool),
    ("my_none", my_none),
]

print(f"{'Name':<12} {'Value':<12} {'Type':<12} {'bool()':<8} {'id()'}")
print("-" * 65)
for name, val in variables:
    print(
        f"{name:<12} {str(val):<12} {type(val).__name__:<12} "
        f"{str(bool(val)):<8} {id(val)}"
    )


# ╔═══════════════════════════════════════════════════════════════════════════╗
# ║ EXERCISE 2 - Temperature Converter                                      ║
# ║                                                                         ║
# ║ Given a temperature in Celsius, convert it to:                           ║
# ║   1. Fahrenheit: F = C * 9/5 + 32                                       ║
# ║   2. Kelvin: K = C + 273.15                                             ║
# ║                                                                         ║
# ║ Test with: 0, 100, 37.5, and -40                                        ║
# ║ Print each result rounded to 2 decimal places.                          ║
# ║                                                                         ║
# ║ FUN FACT: -40 is the same in both Celsius and Fahrenheit!               ║
# ╚═══════════════════════════════════════════════════════════════════════════╝

print("\n" + "=" * 70)
print("EXERCISE 2 SOLUTION")
print("=" * 70)

test_temps = [0, 100, 37.5, -40]

print(f"{'Celsius':>10} {'Fahrenheit':>12} {'Kelvin':>10}")
print("-" * 35)
for celsius in test_temps:
    fahrenheit = celsius * 9 / 5 + 32
    kelvin = celsius + 273.15
    print(f"{celsius:>10.2f} {fahrenheit:>12.2f} {kelvin:>10.2f}")

print("\nNotice: -40 C == -40 F (they're the same!)")


# ╔═══════════════════════════════════════════════════════════════════════════╗
# ║ EXERCISE 3 - Variable Swap and Unpack                                   ║
# ║                                                                         ║
# ║ Part A: Given a = 100 and b = 200, swap their values WITHOUT using      ║
# ║         a temporary variable. Print before and after.                    ║
# ║                                                                         ║
# ║ Part B: Given the list [10, 20, 30, 40, 50], unpack it into             ║
# ║         five variables (v1 through v5) and print each one.              ║
# ║                                                                         ║
# ║ Part C: Given the list [1, 2, 3, 4, 5, 6, 7, 8, 9], unpack the        ║
# ║         first value into 'head', and the rest into 'tail'.             ║
# ║         (HINT: use the * operator: head, *tail = ...)                   ║
# ╚═══════════════════════════════════════════════════════════════════════════╝

print("\n" + "=" * 70)
print("EXERCISE 3 SOLUTION")
print("=" * 70)

# Part A: Swap
print("Part A: Swap")
a = 100
b = 200
print(f"Before: a={a}, b={b}")
a, b = b, a
print(f"After:  a={a}, b={b}")

# Part B: Unpack list
print("\nPart B: Unpack")
values = [10, 20, 30, 40, 50]
v1, v2, v3, v4, v5 = values
print(f"v1={v1}, v2={v2}, v3={v3}, v4={v4}, v5={v5}")

# Part C: Head and tail
print("\nPart C: Head and Tail")
numbers = [1, 2, 3, 4, 5, 6, 7, 8, 9]
head, *tail = numbers
print(f"head = {head}")
print(f"tail = {tail}")

# Bonus: first, middle, last
first, *middle, last = numbers
print(f"\nfirst = {first}, middle = {middle}, last = {last}")


# ╔═══════════════════════════════════════════════════════════════════════════╗
# ║ EXERCISE 4 - Type Conversion Challenge                                  ║
# ║                                                                         ║
# ║ Given these string inputs (simulating user input):                      ║
# ║   age_str = "25"                                                        ║
# ║   price_str = "19.99"                                                   ║
# ║   is_member_str = "True"                                                ║
# ║   quantity_str = "3"                                                    ║
# ║                                                                         ║
# ║ Convert them to appropriate types and calculate:                        ║
# ║   1. Total cost = price * quantity                                      ║
# ║   2. Discount (10% off if member, 0% otherwise)                         ║
# ║   3. Final price after discount                                         ║
# ║   4. Can the person buy alcohol? (age >= 21)                            ║
# ║                                                                         ║
# ║ Print all results with proper formatting.                               ║
# ╚═══════════════════════════════════════════════════════════════════════════╝

print("\n" + "=" * 70)
print("EXERCISE 4 SOLUTION")
print("=" * 70)

# Simulated user inputs (all strings)
age_str = "25"
price_str = "19.99"
is_member_str = "True"
quantity_str = "3"

# Convert to proper types
age = int(age_str)
price = float(price_str)
is_member = is_member_str == "True"  # Can't use bool("True")!
quantity = int(quantity_str)

print(f"Age: {age} (type: {type(age).__name__})")
print(f"Price: ${price} (type: {type(price).__name__})")
print(f"Member: {is_member} (type: {type(is_member).__name__})")
print(f"Quantity: {quantity} (type: {type(quantity).__name__})")

# Calculations
total_cost = price * quantity
discount_rate = 0.10 if is_member else 0.0
discount_amount = total_cost * discount_rate
final_price = total_cost - discount_amount
can_buy_alcohol = age >= 21

print(f"\nTotal cost: ${total_cost:.2f}")
print(f"Discount ({discount_rate:.0%}): -${discount_amount:.2f}")
print(f"Final price: ${final_price:.2f}")
print(f"Can buy alcohol (age >= 21): {can_buy_alcohol}")

# NOTE: bool("True") returns True, but bool("False") ALSO returns True!
# Because "False" is a non-empty string (truthy). Be careful!
print(f'\nWarning: bool("False") = {bool("False")} (non-empty = truthy!)')
print('Use:  is_member = (text == "True")  instead of bool(text)')


# ╔═══════════════════════════════════════════════════════════════════════════╗
# ║ EXERCISE 5 - Memory Detective                                          ║
# ║                                                                         ║
# ║ Investigate Python's memory behavior:                                   ║
# ║                                                                         ║
# ║ Part A: Create two variables with the value 256.                        ║
# ║         Check if they're the same object (use 'is').                    ║
# ║         Do the same with 257. Explain the difference.                   ║
# ║                                                                         ║
# ║ Part B: Create a list a = [1, 2, 3]. Create b = a.                     ║
# ║         Modify b (append 4). Print both a and b.                        ║
# ║         Explain why a changed too.                                      ║
# ║         Then create c = a.copy(). Modify c (append 5).                  ║
# ║         Print a and c. Explain why a did NOT change.                    ║
# ║                                                                         ║
# ║ Part C: Create s1 = "hello" and s2 = "hello".                          ║
# ║         Check if s1 is s2. Then try s1 = "hello world" and             ║
# ║         s2 = "hello world". Check again. Explain the results.          ║
# ╚═══════════════════════════════════════════════════════════════════════════╝

print("\n" + "=" * 70)
print("EXERCISE 5 SOLUTION")
print("=" * 70)

# Part A: Integer caching
print("Part A: Integer Caching")
a = 256
b = 256
print("a = 256, b = 256")
print(f"a is b? {a is b}")
print(f"id(a) = {id(a)}, id(b) = {id(b)}")
print("Python caches integers from -5 to 256 for performance.")

a = 257
b = 257
print("\na = 257, b = 257")
print(f"a is b? {a is b}")
print(f"id(a) = {id(a)}, id(b) = {id(b)}")
print("Beyond 256, Python MAY create separate objects.")
print("(Behavior depends on context and Python implementation.)")

# Part B: List aliasing vs copying
print("\nPart B: List Aliasing vs Copying")
a = [1, 2, 3]
b = a           # b is an ALIAS (same object)
print(f"a = {a}, b = a (alias)")
print(f"a is b? {a is b}")

b.append(4)
print("\nAfter b.append(4):")
print(f"a = {a}")  # a is ALSO changed!
print(f"b = {b}")
print("Both changed because a and b point to the SAME list!")

c = a.copy()    # c is an independent COPY
c.append(5)
print("\nc = a.copy(), then c.append(5):")
print(f"a = {a}")  # a is NOT changed
print(f"c = {c}")
print("Only c changed because .copy() creates a NEW list object.")

# Part C: String interning
print("\nPart C: String Interning")
s1 = "hello"
s2 = "hello"
print('s1 = "hello", s2 = "hello"')
print(f"s1 is s2? {s1 is s2}")
print("Simple strings are often 'interned' (shared) by Python.")

s1 = "hello world"
s2 = "hello world"
print('\ns1 = "hello world", s2 = "hello world"')
print(f"s1 is s2? {s1 is s2}")
print("Strings with spaces may or may not be interned.")
print("Never rely on 'is' for string comparison -- use '=='!")

print("\n" + "=" * 70)
print("END OF LESSON 08: DATA TYPES AND VARIABLES")
print("=" * 70)
print("Congratulations! You now understand:")
print("  - Variables: creation, naming, reassignment")
print("  - Assignment operators: =, +=, -=, *=, etc.")
print("  - int: whole numbers with no size limit")
print("  - float: decimal numbers (beware of imprecision!)")
print("  - str: text with quotes, escape chars, f-strings")
print("  - bool: True/False and truthy/falsy values")
print("  - None: the 'no value' type")
print("  - Type checking with type() and isinstance()")
print("  - Type conversion with int(), float(), str(), bool()")
print("  - Dynamic typing, constants convention, id() and memory")
print("  - Mutable vs immutable objects")
print("\nNext up: More complex data structures (lists, dicts, tuples)!")
