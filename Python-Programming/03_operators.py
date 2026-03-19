import math

# ============================================================================
#                         OPERATORS IN PYTHON
# ============================================================================
# Operators are special symbols (or keywords) that perform operations on
# values and variables. They are the verbs of programming -- they MAKE
# THINGS HAPPEN.
#
# WHY DO OPERATORS MATTER?
# ------------------------
# Every useful program needs to calculate, compare, or combine values.
# Operators are how you express these actions in code:
#   - Calculate a total price (arithmetic)
#   - Check if a password matches (comparison)
#   - Decide if BOTH conditions are true (logical)
#
# REAL-WORLD ANALOGY:
# Think of operators like the buttons on a calculator. Each button
# performs a specific action: add, subtract, multiply, etc. Python's
# operators work the same way but go far beyond basic math -- they
# also let you compare values, combine conditions, and more.
#
# CATEGORIES OF OPERATORS:
#   1. Arithmetic    (+, -, *, /, //, %, **)
#   2. Comparison    (==, !=, <, >, <=, >=)
#   3. Logical       (and, or, not)
#   4. Bitwise       (&, |, ^, ~, <<, >>)
#   5. Membership    (in, not in)
#   6. Identity      (is, is not)
# ============================================================================


# ════════════════════════════════════════════════════════════════════════════
# SECTION 1: ARITHMETIC OPERATORS
# ════════════════════════════════════════════════════════════════════════════
# Arithmetic operators perform mathematical calculations.
# They work on numbers (int and float) just like a calculator.
#
# REAL-WORLD ANALOGY:
# Imagine you are a cashier at a grocery store. You need to:
#   - ADD prices together (+)
#   - SUBTRACT a discount (-)
#   - MULTIPLY quantity by price (*)
#   - DIVIDE a bill among friends (/)
# These are all arithmetic operations you do every day!
# ════════════════════════════════════════════════════════════════════════════


# ── 1.1 Addition (+) ──────────────────────────────────────────────────────
# Adds two values together. Works on integers, floats, and even strings
# (concatenation).

print("=== ADDITION (+) ===")

# Example: Adding integers
apples = 5
oranges = 3
total_fruit = apples + oranges
print(f"{apples} apples + {oranges} oranges = {total_fruit} fruits")

# Example: Adding floats
price1 = 19.99
price2 = 5.49
total_price = price1 + price2
print(f"Total price: ${total_price}")  # 25.48

# Example: Adding int and float (result is always float)
whole = 10
decimal = 3.5
result = whole + decimal
print(f"10 + 3.5 = {result}")        # 13.5
print(f"Type: {type(result)}")        # <class 'float'>

# Example: String concatenation (NOT mathematical addition!)
first_name = "Ali"
last_name = "Yilmaz"
full_name = first_name + " " + last_name
print(f"Full name: {full_name}")      # Ali Yilmaz


# ── 1.2 Subtraction (-) ──────────────────────────────────────────────────
# Subtracts the right value from the left value.

print("\n=== SUBTRACTION (-) ===")

# Example: Basic subtraction
balance = 1000
withdrawal = 350
remaining = balance - withdrawal
print(f"Balance after withdrawal: ${remaining}")  # 650

# Example: Negative results are perfectly fine
temperature_morning = 5
temperature_drop = 12
temperature_now = temperature_morning - temperature_drop
print(f"Current temperature: {temperature_now}C")  # -7

# Example: Unary minus (negating a value)
speed = 60
reverse_speed = -speed
print(f"Reverse speed: {reverse_speed}")  # -60


# ── 1.3 Multiplication (*) ────────────────────────────────────────────────
# Multiplies two values. Also works on strings (repetition).

print("\n=== MULTIPLICATION (*) ===")

# Example: Basic multiplication
price_per_item = 29.99
quantity = 4
total = price_per_item * quantity
print(f"4 items at $29.99 each = ${total}")  # 119.96

# Example: Area calculation
length = 15
width = 8
area = length * width
print(f"Area of {length}x{width} rectangle = {area} sq units")

# Example: String repetition (a fun Python feature!)
line = "-" * 40
print(line)  # ----------------------------------------
cheer = "Hip! " * 3
print(cheer)  # Hip! Hip! Hip!


# ── 1.4 True Division (/) ─────────────────────────────────────────────────
# Divides the left value by the right. ALWAYS returns a float.
#
# IMPORTANT: Even if the result is a whole number, / returns a float!
# This is a common surprise for beginners.

print("\n=== TRUE DIVISION (/) ===")

# Example: Simple division
total_bill = 120
num_people = 4
per_person = total_bill / num_people
print(f"Each person pays: ${per_person}")   # 30.0 (float!)
print(f"Type: {type(per_person)}")          # <class 'float'>

# Example: Non-even division
pizza_slices = 7
friends = 3
slices_each = pizza_slices / friends
print(f"Slices per friend: {slices_each}")  # 2.3333...

# Example: Division by zero -- CRASH!
# Uncommenting the next line would cause a ZeroDivisionError:
# result = 10 / 0  # ZeroDivisionError: division by zero

# Always check before dividing:
denominator = 0
if denominator != 0:
    result = 10 / denominator
else:
    print("Cannot divide by zero!")


# ── 1.5 Integer (Floor) Division (//) ─────────────────────────────────────
# Divides and rounds DOWN to the nearest integer.
#
# WHY DOES THIS EXIST?
# Sometimes you ONLY want the whole number part of a division.
# For example: "How many full boxes can I fill with 17 items if each
# box holds 5?" Answer: 17 // 5 = 3 boxes (with 2 left over).
#
# REAL-WORLD ANALOGY:
# Think of it like cutting a rope. If you have 17 meters of rope and
# need 5-meter pieces, you can cut exactly 3 full pieces. You cannot
# cut 3.4 pieces -- a partial piece is not a complete piece!

print("\n=== FLOOR DIVISION (//) ===")

# Example: How many full teams?
total_players = 23
team_size = 5
full_teams = total_players // team_size
print(f"{total_players} players / {team_size} per team = "
      f"{full_teams} full teams")  # 4

# Example: Converting minutes to hours
total_minutes = 150
hours = total_minutes // 60
remaining_mins = total_minutes % 60  # (we'll cover % next)
print(f"{total_minutes} minutes = {hours}h {remaining_mins}m")

# Example: True division vs floor division comparison
print(f"17 / 5  = {17 / 5}")     # 3.4  (true division)
print(f"17 // 5 = {17 // 5}")    # 3    (floor division)

# GOTCHA: Floor division with negative numbers rounds DOWN, not toward 0!
print(f"-17 // 5  = {-17 // 5}")   # -4 (not -3!)
print(f"-17 / 5   = {-17 / 5}")    # -3.4
# -3.4 rounded DOWN (toward negative infinity) is -4

# Example: With floats, // still rounds down but returns a float
print(f"17.0 // 5 = {17.0 // 5}")  # 3.0 (float, but rounded)


# ── 1.6 Modulo (%) ────────────────────────────────────────────────────────
# Returns the REMAINDER after division.
#
# REAL-WORLD ANALOGY -- THE CLOCK:
# Think of a 12-hour clock. If it is 10:00 and you add 5 hours,
# what time is it? Not 15:00 on a 12-hour clock! It is 3:00.
# That is because 15 % 12 = 3. The clock "wraps around."
#
# Modulo is the "wrapping" operator. It tells you what is LEFT OVER
# after dividing evenly.

print("\n=== MODULO (%) ===")

# Example: Basic remainder
print(f"17 % 5 = {17 % 5}")    # 2 (17 = 5*3 + 2)
print(f"20 % 5 = {20 % 5}")    # 0 (divides evenly)
print(f"3 % 7  = {3 % 7}")     # 3 (3 is less than 7, so remainder is 3)

# USE CASE 1: Check if a number is even or odd
number = 42
if number % 2 == 0:
    print(f"{number} is EVEN")
else:
    print(f"{number} is ODD")

# USE CASE 2: Check if divisible
year = 2024
if year % 4 == 0:
    print(f"{year} might be a leap year (divisible by 4)")

# USE CASE 3: Clock wrapping (12-hour clock)
current_hour = 10
hours_later = 5
new_hour = (current_hour + hours_later) % 12
print(f"{current_hour}:00 + {hours_later} hours = {new_hour}:00")  # 3

# USE CASE 4: Cycling through a list
colors = ["red", "green", "blue"]
for i in range(8):
    color = colors[i % len(colors)]
    print(f"  Item {i}: {color}")
# This cycles: red, green, blue, red, green, blue, red, green

# USE CASE 5: Extract digits
number = 1234
last_digit = number % 10
print(f"Last digit of {number}: {last_digit}")  # 4


# ── 1.7 Exponentiation (**) ───────────────────────────────────────────────
# Raises a number to a power. a ** b means "a raised to the power of b."
#
# REAL-WORLD ANALOGY:
# Compound interest! If you invest $100 at 5% annual interest:
#   After 1 year: 100 * 1.05^1 = $105
#   After 10 years: 100 * 1.05^10 = $162.89
# The ** operator calculates that exponent.

print("\n=== EXPONENTIATION (**) ===")

# Example: Basic powers
print(f"2 ** 3  = {2 ** 3}")     # 8 (2 * 2 * 2)
print(f"5 ** 2  = {5 ** 2}")     # 25
print(f"10 ** 0 = {10 ** 0}")    # 1 (anything to the power 0 is 1)

# Example: Square root (power of 0.5)
print(f"25 ** 0.5 = {25 ** 0.5}")  # 5.0

# Example: Compound interest
principal = 1000
rate = 0.05
years = 10
future_value = principal * (1 + rate) ** years
print(f"${principal} at {rate*100}% for {years} years = "
      f"${future_value:.2f}")

# ** vs math.pow():
# Both calculate powers, but there are differences:
print(f"2 ** 10        = {2 ** 10}")           # 1024 (int)
print(f"math.pow(2,10) = {math.pow(2, 10)}")   # 1024.0 (always float!)

# ** can handle very large integers natively:
big_number = 2 ** 100
print(f"2 ** 100 = {big_number}")  # Huge integer, no overflow!
# math.pow would return a float and lose precision for huge numbers

# ** supports negative exponents (reciprocals):
print(f"2 ** -3 = {2 ** -3}")     # 0.125 (= 1/8)


# ── 1.8 Operator Precedence (PEMDAS) ──────────────────────────────────────
# When an expression has multiple operators, Python follows a specific
# order -- just like math class!
#
# PEMDAS (from highest to lowest priority):
#   P  - Parentheses ()          (evaluated first)
#   E  - Exponentiation **
#   M  - Multiplication *
#   D  - Division / // %
#   A  - Addition +
#   S  - Subtraction -
#
# Operators with the same precedence are evaluated LEFT TO RIGHT
# (except **, which is RIGHT TO LEFT).
#
# REAL-WORLD ANALOGY:
# Think of it like a recipe. You chop vegetables BEFORE you cook them.
# Some steps must happen in order. Parentheses let you override the
# default order, like saying "do THIS step first."

print("\n=== OPERATOR PRECEDENCE ===")

# Example 1: Multiplication before addition
result = 2 + 3 * 4
print(f"2 + 3 * 4 = {result}")        # 14, NOT 20
print(f"(2 + 3) * 4 = {(2 + 3) * 4}")  # 20 (parentheses override)

# Example 2: Exponentiation before multiplication
result = 2 * 3 ** 2
print(f"2 * 3 ** 2 = {result}")        # 18, NOT 36
print(f"(2 * 3) ** 2 = {(2 * 3) ** 2}")  # 36

# Example 3: Complex expression
result = 10 + 20 * 3 / 2 - 5
# Step by step:
#   20 * 3 = 60    (multiplication first)
#   60 / 2 = 30.0  (then division, left to right)
#   10 + 30.0 = 40.0  (then addition)
#   40.0 - 5 = 35.0   (then subtraction)
print(f"10 + 20 * 3 / 2 - 5 = {result}")  # 35.0

# Example 4: Right-to-left for exponentiation
result = 2 ** 3 ** 2
# This is 2 ** (3 ** 2) = 2 ** 9 = 512, NOT (2 ** 3) ** 2 = 64
print(f"2 ** 3 ** 2 = {result}")  # 512

# BEST PRACTICE: When in doubt, USE PARENTHESES!
# Even if not required, they make your code clearer.
total = (price_per_item * quantity) + (5.99 * 2)
print(f"Clear with parens: {total}")


# ── 1.9 Augmented Assignment Operators ─────────────────────────────────────
# Shorthand for modifying a variable and assigning the result back.
#
# Instead of writing: x = x + 5
# You can write:      x += 5
#
# These exist for ALL arithmetic operators.

print("\n=== AUGMENTED ASSIGNMENT ===")

score = 100
print(f"Starting score: {score}")

score += 10    # score = score + 10
print(f"After += 10: {score}")    # 110

score -= 25    # score = score - 25
print(f"After -= 25: {score}")    # 85

score *= 2     # score = score * 2
print(f"After *= 2: {score}")     # 170

score /= 4     # score = score / 4
print(f"After /= 4: {score}")     # 42.5

score //= 3    # score = score // 3
print(f"After //= 3: {score}")    # 14.0

score %= 5     # score = score % 5
print(f"After %= 5: {score}")     # 4.0

score **= 3    # score = score ** 3
print(f"After **= 3: {score}")    # 64.0

# A practical example: accumulating a total
prices = [19.99, 5.49, 12.00, 8.75]
total = 0
for p in prices:
    total += p
print(f"Cart total: ${total:.2f}")  # $46.23


# ════════════════════════════════════════════════════════════════════════════
# SECTION 2: COMPARISON OPERATORS
# ════════════════════════════════════════════════════════════════════════════
# Comparison operators compare two values and return True or False.
# They are the foundation of all decision-making in programs.
#
# REAL-WORLD ANALOGY:
# Think of a bouncer at a club. They CHECK conditions:
#   - Is this person's age >= 18?   (comparison)
#   - Is their name on the list?    (membership, covered later)
# The answer is always YES (True) or NO (False).
# ════════════════════════════════════════════════════════════════════════════


# ── 2.1 Basic Comparison Operators ────────────────────────────────────────

print("\n=== COMPARISON OPERATORS ===")

a = 10
b = 20

print(f"{a} == {b} -> {a == b}")   # False (equal to?)
print(f"{a} != {b} -> {a != b}")   # True  (not equal to?)
print(f"{a} <  {b} -> {a < b}")    # True  (less than?)
print(f"{a} >  {b} -> {a > b}")    # False (greater than?)
print(f"{a} <= {b} -> {a <= b}")   # True  (less than or equal?)
print(f"{a} >= {b} -> {a >= b}")   # False (greater than or equal?)

# Example: Checking exam results
exam_score = 72
passing_grade = 60
print(f"\nExam score: {exam_score}")
print(f"Passed? {exam_score >= passing_grade}")  # True

# Example: Checking equality
password_input = "secret123"
correct_password = "secret123"
print(f"Password correct? {password_input == correct_password}")  # True


# ── 2.2 Comparing Different Types ─────────────────────────────────────────
# Python can compare int and float (it converts automatically).
# But comparing int and str is NOT allowed with < > <= >=.

print("\n=== COMPARING DIFFERENT TYPES ===")

# int vs float -- works fine!
print(f"10 == 10.0 -> {10 == 10.0}")    # True
print(f"10 > 9.5   -> {10 > 9.5}")      # True

# int vs str -- equality check returns False (no error)
print(f"10 == '10' -> {10 == '10'}")     # False (different types!)

# But ordering comparison would raise TypeError:
# print(10 > "5")  # TypeError: '>' not supported between int and str
# This is Python protecting you from comparing apples to oranges!

# float precision gotcha:
print(f"0.1 + 0.2 == 0.3 -> {0.1 + 0.2 == 0.3}")  # False!
print(f"0.1 + 0.2 = {0.1 + 0.2}")  # 0.30000000000000004
# Use math.isclose() for float comparison:
print(f"math.isclose(0.1+0.2, 0.3) -> {math.isclose(0.1 + 0.2, 0.3)}")


# ── 2.3 Chained Comparisons ───────────────────────────────────────────────
# Python has a SPECIAL feature that most languages do not have:
# You can chain comparisons like in math notation!
#
# Instead of: x > 0 and x < 100
# You write:  0 < x < 100
# This is more readable and closer to how we think.

print("\n=== CHAINED COMPARISONS ===")

x = 42

# Check if x is between 1 and 100
print(f"Is {x} between 1 and 100? {1 <= x <= 100}")  # True

# Check if three values are in ascending order
a, b, c = 10, 20, 30
print(f"Are {a}, {b}, {c} in order? {a < b < c}")  # True

# You can chain as many as you want
temperature = 22
is_comfortable = 18 <= temperature <= 26
print(f"Is {temperature}C comfortable? {is_comfortable}")  # True

# This also works with ==
x = 5
print(f"Is x==5==5? {x == 5 == 5}")  # True

# Equivalent WITHOUT chaining (less readable):
print(f"Same thing: {x == 5 and 5 == 5}")  # True


# ── 2.4 == vs is (VERY IMPORTANT!) ────────────────────────────────────────
# == checks VALUE equality: "Do these have the same content?"
# is checks IDENTITY: "Are these the EXACT SAME object in memory?"
#
# REAL-WORLD ANALOGY:
# Imagine two houses that look identical (same color, same size).
#   ==  asks: "Do these houses look the same?" (YES)
#   is  asks: "Are these the SAME house?" (NO, they are two houses!)
#
# RULE OF THUMB:
#   - Use == for comparing values (almost always)
#   - Use 'is' ONLY for None, True, False

print("\n=== == vs is ===")

# Example with small integers (Python caches -5 to 256)
a = 256
b = 256
print(f"a == b: {a == b}")   # True (same value)
print(f"a is b: {a is b}")   # True (Python reuses small int objects)

# Example with larger integers
a = 1000
b = 1000
print(f"a == b: {a == b}")   # True (same value)
print(f"a is b: {a is b}")   # Could be True or False! Don't rely on it.

# Example with lists
list1 = [1, 2, 3]
list2 = [1, 2, 3]
list3 = list1         # list3 points to the SAME object as list1

print(f"\nlist1 == list2: {list1 == list2}")  # True (same content)
print(f"list1 is list2: {list1 is list2}")    # False (different objects)
print(f"list1 is list3: {list1 is list3}")    # True (same object!)

# Modify list1 and watch what happens:
list1.append(4)
print(f"list3 after modifying list1: {list3}")  # [1, 2, 3, 4]
print(f"list2 unchanged: {list2}")               # [1, 2, 3]

# The CORRECT use of 'is': checking for None
value = None
if value is None:
    print("Value is None (correct way to check!)")
# NEVER do: if value == None  (it works but is bad practice)


# ── 2.5 Comparing Strings (Lexicographic Order) ──────────────────────────
# Strings are compared character by character using Unicode values.
# This is called "lexicographic" (dictionary) order.
#
# REAL-WORLD ANALOGY:
# Think of how words are ordered in a dictionary. "apple" comes before
# "banana" because 'a' comes before 'b' in the alphabet.

print("\n=== STRING COMPARISON ===")

print(f"'apple' < 'banana': {'apple' < 'banana'}")    # True
print(f"'cat' == 'cat': {'cat' == 'cat'}")             # True
print(f"'Cat' == 'cat': {'Cat' == 'cat'}")             # False! (case)

# Uppercase letters come BEFORE lowercase in Unicode
print(f"'A' < 'a': {'A' < 'a'}")          # True
print(f"ord('A')={ord('A')}, ord('a')={ord('a')}")  # 65, 97

# Comparing strings of different lengths
print(f"'app' < 'apple': {'app' < 'apple'}")  # True (shorter = smaller)

# Practical use: sorting names
names = ["Charlie", "Alice", "Bob"]
names.sort()
print(f"Sorted names: {names}")  # ['Alice', 'Bob', 'Charlie']


# ── 2.6 Common Mistake: = vs == ──────────────────────────────────────────
# =  is ASSIGNMENT (putting a value into a variable)
# == is COMPARISON (checking if two values are equal)
#
# This is one of the most common bugs for beginners!

print("\n=== = vs == (COMMON MISTAKE) ===")

x = 10         # ASSIGNMENT: "x now holds the value 10"
print(x == 10)  # COMPARISON: "is x equal to 10?" -> True

# WRONG (this would be a syntax error in an if statement):
# if x = 10:  # SyntaxError! Python protects you here.
#     print("x is 10")

# CORRECT:
if x == 10:
    print("x is 10 (correct way)")

# Python 3.8+ has the walrus operator (:=) for assignment in expressions,
# but that is an advanced topic.


# ════════════════════════════════════════════════════════════════════════════
# SECTION 3: LOGICAL OPERATORS
# ════════════════════════════════════════════════════════════════════════════
# Logical operators combine boolean expressions.
# They let you build complex conditions from simple ones.
#
# REAL-WORLD ANALOGY:
# To get into a concert, you need a ticket AND an ID.
# To get a discount, you need to be a student OR a senior.
# If you are NOT a member, you pay full price.
#
#   and -> BOTH must be True
#   or  -> AT LEAST ONE must be True
#   not -> Flips True to False (and vice versa)
# ════════════════════════════════════════════════════════════════════════════


# ── 3.1 and Operator ─────────────────────────────────────────────────────
# Returns True only if BOTH sides are True.
#
# TRUTH TABLE:
#   True  and True   -> True
#   True  and False  -> False
#   False and True   -> False
#   False and False  -> False

print("\n=== and OPERATOR ===")

# Truth table demonstration
print("True  and True  =", True and True)
print("True  and False =", True and False)
print("False and True  =", False and True)
print("False and False =", False and False)

# Example: Both conditions must be met
age = 25
has_license = True

if age >= 18 and has_license:
    print("You can drive!")
else:
    print("You cannot drive.")

# Example: Number range check
score = 85
if score >= 0 and score <= 100:
    print(f"Valid score: {score}")

# Example: Multiple conditions
username = "admin"
password = "secure123"
is_active = True

if username == "admin" and password == "secure123" and is_active:
    print("Login successful!")


# ── 3.2 or Operator ──────────────────────────────────────────────────────
# Returns True if AT LEAST ONE side is True.
#
# TRUTH TABLE:
#   True  or True   -> True
#   True  or False  -> True
#   False or True   -> True
#   False or False  -> False

print("\n=== or OPERATOR ===")

# Truth table demonstration
print("True  or True  =", True or True)
print("True  or False =", True or False)
print("False or True  =", False or True)
print("False or False =", False or False)

# Example: At least one condition must be met
is_student = False
is_senior = True

if is_student or is_senior:
    print("You get a discount!")

# Example: Weekend check
day = "Saturday"
if day == "Saturday" or day == "Sunday":
    print(f"{day} is a weekend day!")

# Example: Input validation
user_input = ""
if user_input == "" or user_input is None:
    print("Please enter a value!")


# ── 3.3 not Operator ─────────────────────────────────────────────────────
# Flips a boolean value. True becomes False, False becomes True.

print("\n=== not OPERATOR ===")

print(f"not True  = {not True}")
print(f"not False = {not False}")

# Example: Checking if NOT something
is_logged_in = False
if not is_logged_in:
    print("Please log in first!")

# Example: Inverting a condition
numbers = [1, 2, 3, 4, 5]
target = 99
if target not in numbers:
    print(f"{target} is not in the list")

# Example: Toggle a flag
dark_mode = True
dark_mode = not dark_mode
print(f"Dark mode toggled to: {dark_mode}")  # False


# ── 3.4 Short-Circuit Evaluation ──────────────────────────────────────────
# Python is LAZY (in a good way!). It stops evaluating as soon as it
# knows the final result.
#
# For 'and': If the first value is False, Python does NOT check the second
#            (because False and ANYTHING is False).
#
# For 'or': If the first value is True, Python does NOT check the second
#           (because True or ANYTHING is True).
#
# WHY THIS MATTERS: It prevents errors and improves performance!

print("\n=== SHORT-CIRCUIT EVALUATION ===")

# Example: Preventing division by zero
denominator = 0
if denominator != 0 and (10 / denominator > 2):
    print("Result is greater than 2")
else:
    print("Skipped division (denominator is 0)")
# Python never evaluates 10/0 because 'denominator != 0' is False!

# Example: Checking list before accessing element
my_list = []
if len(my_list) > 0 and my_list[0] == "hello":
    print("First element is hello")
else:
    print("List is empty or first element is not hello")
# Python never tries my_list[0] because len(my_list) > 0 is False.

# Example: 'or' short-circuit for default values
name = ""
display_name = name or "Anonymous"
print(f"Display name: {display_name}")  # "Anonymous"

name = "Alice"
display_name = name or "Anonymous"
print(f"Display name: {display_name}")  # "Alice"

# HOW THIS WORKS:
# Python's 'and' and 'or' return ACTUAL VALUES, not just True/False!
# 'or' returns the first truthy value, or the last value if all falsy.
# 'and' returns the first falsy value, or the last value if all truthy.

print(f"0 or 'hello'  = {0 or 'hello'}")       # 'hello'
print(f"'hi' or 'bye' = {'hi' or 'bye'}")       # 'hi'
print(f"'' or 0 or [] = {'' or 0 or []}")        # []
print(f"'hi' and 'bye' = {'hi' and 'bye'}")      # 'bye'
print(f"0 and 'hello'  = {0 and 'hello'}")       # 0


# ── 3.5 Truthy and Falsy Values ───────────────────────────────────────────
# In Python, EVERY value has a boolean interpretation.
# This means you can use non-boolean values in conditions!
#
# FALSY values (evaluate to False):
#   False, None, 0, 0.0, "", [], (), {}, set()
# EVERYTHING ELSE is TRUTHY.

print("\n=== TRUTHY AND FALSY ===")

# These are all falsy:
falsy_values = [False, None, 0, 0.0, "", [], (), {}, set()]
for val in falsy_values:
    print(f"  bool({str(val):10s}) = {bool(val)}")

# These are all truthy:
truthy_values = [True, 1, -1, 3.14, "hello", [1], (1,), {"a": 1}]
for val in truthy_values:
    print(f"  bool({str(val):10s}) = {bool(val)}")

# Practical usage:
items = [1, 2, 3]
if items:  # Instead of: if len(items) > 0:
    print(f"List has {len(items)} items")

name = ""
if not name:  # Instead of: if name == "":
    print("Name is empty!")


# ── 3.6 De Morgan's Laws ─────────────────────────────────────────────────
# De Morgan's Laws help you simplify NOT applied to complex conditions.
#
#   not (A and B)  ==  (not A) or (not B)
#   not (A or B)   ==  (not A) and (not B)
#
# REAL-WORLD ANALOGY:
# "It's NOT true that I have a ticket AND an ID"
# means "I don't have a ticket OR I don't have an ID."

print("\n=== DE MORGAN'S LAWS ===")

a_val = True
b_val = False

# Law 1: not (A and B) == (not A) or (not B)
result1 = not (a_val and b_val)
result2 = (not a_val) or (not b_val)
print(f"not (True and False) = {result1}")
print(f"(not True) or (not False) = {result2}")
print(f"Same? {result1 == result2}")  # True

# Law 2: not (A or B) == (not A) and (not B)
result1 = not (a_val or b_val)
result2 = (not a_val) and (not b_val)
print(f"not (True or False) = {result1}")
print(f"(not True) and (not False) = {result2}")
print(f"Same? {result1 == result2}")  # True

# Practical refactoring example:
age = 15
has_id = False

# Original (harder to read):
if not (age >= 18 and has_id):
    print("Access denied (original)")

# Refactored using De Morgan's (clearer intent):
if age < 18 or not has_id:
    print("Access denied (refactored)")


# ── 3.7 Common Patterns ──────────────────────────────────────────────────

print("\n=== COMMON LOGICAL PATTERNS ===")

# Pattern 1: value or default
config_port = 0
port = config_port or 8080
print(f"Server port: {port}")  # 8080 (because 0 is falsy)

# Pattern 2: flag and action (returns second value or False)
verbose = True
message = verbose and "Debug: operation complete"
print(f"Log: {message}")  # "Debug: operation complete"

verbose = False
message = verbose and "Debug: operation complete"
print(f"Log: {message}")  # False

# Pattern 3: Combining multiple checks cleanly


def can_vote(age, is_citizen, is_registered):
    """Check if a person can vote."""
    return age >= 18 and is_citizen and is_registered


print(f"Can vote? {can_vote(25, True, True)}")    # True
print(f"Can vote? {can_vote(16, True, True)}")     # False
print(f"Can vote? {can_vote(25, True, False)}")    # False


# ════════════════════════════════════════════════════════════════════════════
# SECTION 4: BITWISE OPERATORS (BRIEF INTRODUCTION)
# ════════════════════════════════════════════════════════════════════════════
# Bitwise operators work on numbers at the BINARY (bit) level.
# They manipulate individual 0s and 1s in a number's binary form.
#
# WHEN WOULD YOU USE THESE?
# - Working with hardware or low-level protocols
# - Setting/checking permission flags (like Unix file permissions)
# - Optimizing certain algorithms
# - Color manipulation in graphics (RGB values)
#
# For beginners: you rarely need these, but it's good to know they exist!
# ════════════════════════════════════════════════════════════════════════════

print("\n=== BITWISE OPERATORS ===")

# First, let's understand binary representation
a = 12   # Binary: 1100
b = 10   # Binary: 1010
print(f"a = {a} (binary: {bin(a)})")  # 0b1100
print(f"b = {b} (binary: {bin(b)})")  # 0b1010

# AND (&): Both bits must be 1
print(f"\na & b = {a & b} (binary: {bin(a & b)})")
#   1100
# & 1010
# = 1000 = 8

# OR (|): At least one bit must be 1
print(f"a | b = {a | b} (binary: {bin(a | b)})")
#   1100
# | 1010
# = 1110 = 14

# XOR (^): Exactly one bit must be 1
print(f"a ^ b = {a ^ b} (binary: {bin(a ^ b)})")
#   1100
# ^ 1010
# = 0110 = 6

# NOT (~): Flips all bits (two's complement: ~n = -(n+1))
print(f"~a = {~a}")   # -13

# Left shift (<<): Shifts bits left (multiplies by 2)
print(f"a << 1 = {a << 1}")  # 24 (12 * 2)
print(f"a << 2 = {a << 2}")  # 48 (12 * 4)

# Right shift (>>): Shifts bits right (divides by 2)
print(f"a >> 1 = {a >> 1}")  # 6 (12 / 2)
print(f"a >> 2 = {a >> 2}")  # 3 (12 / 4)

# Practical example: Permission flags
READ = 0b100     # 4
WRITE = 0b010    # 2
EXECUTE = 0b001  # 1

# Combine permissions with OR
user_perms = READ | WRITE  # 6 (binary: 110)
print(f"\nUser permissions: {bin(user_perms)}")

# Check a specific permission with AND
can_read = bool(user_perms & READ)
can_write = bool(user_perms & WRITE)
can_execute = bool(user_perms & EXECUTE)
print(f"Can read? {can_read}")       # True
print(f"Can write? {can_write}")     # True
print(f"Can execute? {can_execute}")  # False

# Quick way to check even/odd with bitwise AND:
number = 17
is_odd = bool(number & 1)
print(f"\n{number} is odd? {is_odd}")  # True (last bit is 1)


# ════════════════════════════════════════════════════════════════════════════
# SECTION 5: MEMBERSHIP AND IDENTITY OPERATORS
# ════════════════════════════════════════════════════════════════════════════
# Membership: in, not in -- checks if a value exists in a sequence
# Identity:   is, is not -- checks if two variables refer to the same object
#
# REAL-WORLD ANALOGY (Membership):
# Think of a guest list at a party. "Is John IN the list?" You scan
# through the list checking each name. That is what 'in' does.
#
# REAL-WORLD ANALOGY (Identity):
# Two photos of the Eiffel Tower are == (they look the same) but
# they are NOT 'is' the same (they are different photos). The actual
# Eiffel Tower 'is' itself.
# ════════════════════════════════════════════════════════════════════════════


# ── 5.1 Membership: in, not in ────────────────────────────────────────────

print("\n=== MEMBERSHIP OPERATORS ===")

# With lists
fruits = ["apple", "banana", "cherry", "date"]
print(f"'banana' in fruits: {'banana' in fruits}")      # True
print(f"'mango' in fruits: {'mango' in fruits}")         # False
print(f"'mango' not in fruits: {'mango' not in fruits}")  # True

# With strings (checks for substrings!)
message = "Hello, World!"
print(f"'World' in message: {'World' in message}")      # True
print(f"'world' in message: {'world' in message}")      # False (case!)
print(f"'lo' in message: {'lo' in message}")             # True

# With dictionaries (checks KEYS, not values!)
student = {"name": "Alice", "age": 20, "grade": "A"}
print(f"'name' in student: {'name' in student}")        # True (key)
print(f"'Alice' in student: {'Alice' in student}")      # False (value!)
# To check values, use: 'Alice' in student.values()
print(f"'Alice' in student.values(): "
      f"{'Alice' in student.values()}")                  # True

# With tuples
vowels = ('a', 'e', 'i', 'o', 'u')
letter = 'e'
print(f"'{letter}' in vowels: {letter in vowels}")  # True

# With sets (very fast lookup!)
valid_codes = {100, 200, 301, 404, 500}
code = 404
print(f"{code} in valid_codes: {code in valid_codes}")  # True

# Practical example: input validation
valid_choices = ["yes", "no", "maybe"]
user_choice = "yes"
if user_choice in valid_choices:
    print(f"'{user_choice}' is a valid choice!")


# ── 5.2 Identity: is, is not ─────────────────────────────────────────────

print("\n=== IDENTITY OPERATORS ===")

# RULE: Use 'is' ONLY for comparing with None, True, or False.
# For everything else, use ==.

# Correct use: checking for None
result = None
if result is None:
    print("No result available")

result = 42
if result is not None:
    print(f"Result: {result}")

# Correct use: checking for True/False specifically
flag = True
if flag is True:
    print("Flag is exactly True (not just truthy)")

# Why 'is None' instead of '== None'?
# Because a class can override __eq__ and make x == None return True
# even when x is not None! 'is' cannot be overridden.

# Example showing why 'is' for integers is unreliable:
a = 257
b = 257
print(f"\na == b: {a == b}")   # True (always)
print(f"a is b: {a is b}")    # Unpredictable! Depends on implementation.
# NEVER use 'is' to compare numbers or strings!


# ════════════════════════════════════════════════════════════════════════════
# SECTION 6: EXERCISES
# ════════════════════════════════════════════════════════════════════════════
# Try these exercises to test your understanding!
# Solutions are provided below each exercise.
# ════════════════════════════════════════════════════════════════════════════

print("\n" + "=" * 60)
print("EXERCISES")
print("=" * 60)

# --- Exercise 1 ---
# Calculate the total cost with tax.
# Price: $49.99, Quantity: 3, Tax rate: 8.5%
# Expected output: Total with tax: $162.72

print("\n--- Exercise 1: Total cost with tax ---")
price = 49.99
qty = 3
tax_rate = 0.085
subtotal = price * qty
tax = subtotal * tax_rate
total_with_tax = subtotal + tax
print(f"Subtotal: ${subtotal:.2f}")
print(f"Tax: ${tax:.2f}")
print(f"Total with tax: ${total_with_tax:.2f}")

# --- Exercise 2 ---
# Convert 7385 seconds to hours, minutes, and seconds.
# Hint: Use // and %
# Expected: 2 hours, 3 minutes, 5 seconds

print("\n--- Exercise 2: Time conversion ---")
total_seconds = 7385
hours = total_seconds // 3600
remaining = total_seconds % 3600
minutes = remaining // 60
seconds = remaining % 60
print(f"{total_seconds} seconds = {hours}h {minutes}m {seconds}s")

# --- Exercise 3 ---
# Write a condition that checks if a year is a leap year.
# A year is a leap year if:
#   - divisible by 4 AND not divisible by 100
#   - OR divisible by 400

print("\n--- Exercise 3: Leap year check ---")
year = 2024
is_leap = (year % 4 == 0 and year % 100 != 0) or (year % 400 == 0)
print(f"Is {year} a leap year? {is_leap}")

year = 1900
is_leap = (year % 4 == 0 and year % 100 != 0) or (year % 400 == 0)
print(f"Is {year} a leap year? {is_leap}")  # False (div by 100, not 400)

year = 2000
is_leap = (year % 4 == 0 and year % 100 != 0) or (year % 400 == 0)
print(f"Is {year} a leap year? {is_leap}")  # True (divisible by 400)

# --- Exercise 4 ---
# Given a password string, check if it meets ALL these criteria:
#   - At least 8 characters long
#   - Contains at least one digit
#   - Is not equal to "password"

print("\n--- Exercise 4: Password validation ---")
pwd = "mySecret7"
has_digit = any(char.isdigit() for char in pwd)
is_valid = len(pwd) >= 8 and has_digit and pwd != "password"
print(f"Password '{pwd}' valid? {is_valid}")

pwd = "short1"
has_digit = any(char.isdigit() for char in pwd)
is_valid = len(pwd) >= 8 and has_digit and pwd != "password"
print(f"Password '{pwd}' valid? {is_valid}")  # False (too short)

pwd = "password"
has_digit = any(char.isdigit() for char in pwd)
is_valid = len(pwd) >= 8 and has_digit and pwd != "password"
print(f"Password '{pwd}' valid? {is_valid}")  # False (forbidden + no digit)

# --- Exercise 5 ---
# Use bitwise operators to combine and check permissions.
# Create a user with READ and EXECUTE permissions.
# Then check if they can WRITE.

print("\n--- Exercise 5: Permission system ---")
PERM_READ = 0b100
PERM_WRITE = 0b010
PERM_EXEC = 0b001

user_permissions = PERM_READ | PERM_EXEC  # Combine with OR
print(f"User permissions: {bin(user_permissions)} ({user_permissions})")

can_read = bool(user_permissions & PERM_READ)
can_write = bool(user_permissions & PERM_WRITE)
can_exec = bool(user_permissions & PERM_EXEC)

print(f"Can read?    {can_read}")    # True
print(f"Can write?   {can_write}")   # False
print(f"Can execute? {can_exec}")    # True

# Add write permission
user_permissions |= PERM_WRITE
print(f"\nAfter granting write: {bin(user_permissions)}")
can_write = bool(user_permissions & PERM_WRITE)
print(f"Can write now? {can_write}")  # True


print("\n" + "=" * 60)
print("End of 09_operators.py -- You made it!")
print("=" * 60)
