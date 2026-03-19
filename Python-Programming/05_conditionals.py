import sys

# ============================================================================
#                       CONDITIONALS IN PYTHON
# ============================================================================
# Conditionals let your program make DECISIONS. Based on whether a
# condition is True or False, different code runs.
#
# WHY DO CONDITIONALS MATTER?
# ---------------------------
# Without conditionals, your program would always do the exact same thing
# every time. That is like a robot that can only walk in a straight line.
# Conditionals give your program the ability to CHOOSE -- to react
# differently to different situations.
#
# REAL-WORLD ANALOGY:
# Think of a traffic light:
#   - If the light is GREEN  -> Go
#   - If the light is YELLOW -> Slow down
#   - If the light is RED    -> Stop
# This is EXACTLY how conditionals work in programming. You check a
# condition, and based on the result, you take a specific action.
#
# Another analogy -- a DECISION TREE:
#   Is it raining?
#     YES -> Take an umbrella
#     NO  -> Is it sunny?
#            YES -> Wear sunglasses
#            NO  -> Dress normally
# ============================================================================


# ════════════════════════════════════════════════════════════════════════════
# SECTION 1: THE if STATEMENT
# ════════════════════════════════════════════════════════════════════════════
# The simplest conditional: "IF this condition is true, do this."
#
# SYNTAX:
#   if condition:
#       code to execute (indented!)
#
# KEY RULES:
#   1. The condition must evaluate to True or False (or truthy/falsy)
#   2. A colon (:) is REQUIRED after the condition
#   3. The code block MUST be indented (standard: 4 spaces)
#   4. If the condition is False, the indented block is SKIPPED entirely
#
# REAL-WORLD ANALOGY:
# "If it is cold outside, wear a jacket."
# If it is NOT cold, you just skip that step and move on.
# ════════════════════════════════════════════════════════════════════════════

print("=== SECTION 1: if STATEMENT ===")

# --- Example 1.1: Basic if ---
temperature = 5
print(f"\nTemperature: {temperature}C")

if temperature < 10:
    print("It's cold! Wear a jacket.")
    print("Maybe also bring a scarf.")

# Both print statements run because 5 < 10 is True.

# --- Example 1.2: Condition is False ---
temperature = 25
print(f"\nTemperature: {temperature}C")

if temperature < 10:
    print("It's cold! Wear a jacket.")

print("This line ALWAYS runs (it's not indented under 'if').")
# Notice: "It's cold" does NOT print because 25 < 10 is False.
# But the last line prints regardless, because it's outside the if block.

# --- Example 1.3: Boolean expressions in conditions ---
age = 20
has_ticket = True
is_vip = False

print(f"\nAge: {age}, Has ticket: {has_ticket}, VIP: {is_vip}")

if age >= 18:
    print("You are an adult.")

if has_ticket:
    print("You have a ticket. Welcome!")

if is_vip:
    print("VIP access granted!")
# This last one does NOT print because is_vip is False.

# --- Example 1.4: Truthy/falsy in conditions ---
# Remember: empty strings, 0, None, empty lists are FALSY.
name = "Alice"
if name:  # Non-empty string is truthy
    print(f"\nHello, {name}!")

empty_name = ""
if empty_name:
    print("This will NOT print because empty string is falsy.")

items = [1, 2, 3]
if items:
    print(f"You have {len(items)} items in your cart.")

# --- Example 1.5: Single-line if (legal but discouraged) ---
# You CAN put the body on the same line as 'if':
x = 42
if x > 0:
    print(f"{x} is positive")  # single-line style moved to two lines

# However, PEP 8 (Python style guide) DISCOURAGES this.
# It is harder to read and harder to extend. Prefer the multi-line form:
if x > 0:
    print(f"{x} is positive (better style)")


# ════════════════════════════════════════════════════════════════════════════
# SECTION 2: if-else
# ════════════════════════════════════════════════════════════════════════════
# "If the condition is True, do THIS; otherwise, do THAT."
# This gives you TWO-WAY decisions.
#
# SYNTAX:
#   if condition:
#       code if True
#   else:
#       code if False
#
# REAL-WORLD ANALOGY:
# "If you have money, buy lunch. Otherwise, bring lunch from home."
# One of these two things ALWAYS happens -- never both, never neither.
# ════════════════════════════════════════════════════════════════════════════

print("\n\n=== SECTION 2: if-else ===")

# --- Example 2.1: Age check ---
age = 16
print(f"\nAge: {age}")

if age >= 18:
    print("You are an adult. You can vote!")
else:
    print("You are a minor. You cannot vote yet.")
    years_left = 18 - age
    print(f"Wait {years_left} more year(s).")

# --- Example 2.2: Even or odd ---
number = 17
print(f"\nNumber: {number}")

if number % 2 == 0:
    print(f"{number} is EVEN")
else:
    print(f"{number} is ODD")

# --- Example 2.3: Positive or non-positive ---
value = -3.5
print(f"\nValue: {value}")

if value > 0:
    print(f"{value} is positive")
else:
    print(f"{value} is zero or negative")

# --- Example 2.4: Password check ---
stored_password = "python123"
entered_password = "python123"

if entered_password == stored_password:
    print("\nLogin successful! Welcome back.")
else:
    print("\nIncorrect password. Access denied.")

# --- Example 2.5: File extension check ---
filename = "report.pdf"
print(f"\nFile: {filename}")

if filename.endswith(".pdf"):
    print("This is a PDF document.")
else:
    print("This is not a PDF document.")


# ════════════════════════════════════════════════════════════════════════════
# SECTION 3: if-elif-else
# ════════════════════════════════════════════════════════════════════════════
# For MULTI-WAY decisions (more than two options).
# "elif" is short for "else if".
#
# SYNTAX:
#   if condition1:
#       code for condition1
#   elif condition2:
#       code for condition2
#   elif condition3:
#       code for condition3
#   else:
#       code if NONE of the above
#
# CRITICAL RULE: Only ONE branch executes!
# Python checks conditions from top to bottom and runs the FIRST one
# that is True. Then it SKIPS all the rest, even if they would also
# be True!
#
# REAL-WORLD ANALOGY:
# A restaurant menu ordering system:
#   If you order pizza -> make pizza
#   Elif you order pasta -> make pasta
#   Elif you order salad -> make salad
#   Else -> "Sorry, we don't have that."
# You only get ONE dish per order.
# ════════════════════════════════════════════════════════════════════════════

print("\n\n=== SECTION 3: if-elif-else ===")

# --- Example 3.1: Grade calculator ---
score = 78
print(f"\nExam score: {score}")

if score >= 90:
    grade = "A"
    comment = "Excellent!"
elif score >= 80:
    grade = "B"
    comment = "Very good!"
elif score >= 70:
    grade = "C"
    comment = "Good, but room for improvement."
elif score >= 60:
    grade = "D"
    comment = "You passed, but barely."
else:
    grade = "F"
    comment = "Failed. Please study more."

print(f"Grade: {grade} - {comment}")

# --- Example 3.2: Day of the week ---
day_number = 3
print(f"\nDay number: {day_number}")

if day_number == 1:
    day_name = "Monday"
elif day_number == 2:
    day_name = "Tuesday"
elif day_number == 3:
    day_name = "Wednesday"
elif day_number == 4:
    day_name = "Thursday"
elif day_number == 5:
    day_name = "Friday"
elif day_number == 6:
    day_name = "Saturday"
elif day_number == 7:
    day_name = "Sunday"
else:
    day_name = "Invalid day number"

print(f"Day: {day_name}")

# --- Example 3.3: BMI calculator ---
weight = 75  # kg
height = 1.75  # meters
bmi = weight / (height ** 2)
print(f"\nBMI: {bmi:.1f}")

if bmi < 18.5:
    category = "Underweight"
elif bmi < 25:
    category = "Normal weight"
elif bmi < 30:
    category = "Overweight"
else:
    category = "Obese"

print(f"Category: {category}")

# ── WHY elif INSTEAD OF MULTIPLE if? ─────────────────────────────────────
# This is a VERY important distinction!
#
# With elif: only ONE branch runs (first True condition).
# With multiple if: EVERY True condition runs independently.

print("\n--- elif vs multiple if ---")

score = 95

# Using elif: only prints "A" (stops at first match)
print("With elif:")
if score >= 90:
    print("  Grade: A")
elif score >= 80:
    print("  Grade: B")  # SKIPPED even though 95 >= 80
elif score >= 70:
    print("  Grade: C")  # SKIPPED even though 95 >= 70

# Using multiple if: prints ALL that match!
print("With multiple if:")
if score >= 90:
    print("  Grade: A")  # Prints (95 >= 90)
if score >= 80:
    print("  Grade: B")  # ALSO prints (95 >= 80)!
if score >= 70:
    print("  Grade: C")  # ALSO prints (95 >= 70)!

# The elif version is correct for grading!
# The multiple-if version gives WRONG results here.

# --- Example 3.4: Temperature ranges ---
temp = 28
print(f"\nTemperature: {temp}C")

if temp < 0:
    print("Freezing! Stay inside.")
elif temp < 10:
    print("Very cold. Wear a heavy coat.")
elif temp < 20:
    print("Cool. A light jacket should be fine.")
elif temp < 30:
    print("Warm and pleasant.")
elif temp < 40:
    print("Hot! Stay hydrated.")
else:
    print("Extreme heat! Dangerous conditions.")


# ════════════════════════════════════════════════════════════════════════════
# SECTION 4: NESTED CONDITIONALS
# ════════════════════════════════════════════════════════════════════════════
# You can put an if inside another if. This creates "nested" conditions.
#
# WHEN TO USE:
# When the second decision only matters if the first condition is True.
#
# WHEN NOT TO USE:
# If nesting goes deeper than 2-3 levels, it becomes hard to read.
# Consider refactoring into elif chains or separate functions.
#
# REAL-WORLD ANALOGY:
# Airport security:
#   First, check if you have a boarding pass.
#     YES -> Now check if your bag passes the scanner.
#              YES -> You can board.
#              NO  -> Bag inspection.
#     NO  -> You cannot enter the security area.
# ════════════════════════════════════════════════════════════════════════════

print("\n\n=== SECTION 4: NESTED CONDITIONALS ===")

# --- Example 4.1: Login system ---
stored_username = "admin"
stored_password = "secret123"

entered_username = "admin"
entered_password = "secret123"

print("\n--- Login System ---")
if entered_username == stored_username:
    print("Username correct!")
    if entered_password == stored_password:
        print("Password correct! Access GRANTED.")
    else:
        print("Wrong password! Access DENIED.")
else:
    print("Unknown username! Access DENIED.")

# --- Example 4.2: Movie ticket pricing ---
age = 14
is_student = True
is_weekend = False

print(f"\nAge: {age}, Student: {is_student}, Weekend: {is_weekend}")

if age < 12:
    ticket_price = 5.00
    category = "Child"
elif age >= 65:
    ticket_price = 6.00
    category = "Senior"
else:
    ticket_price = 12.00
    category = "Adult"
    if is_student:
        ticket_price = 8.00
        category = "Student"

# Weekend surcharge applies to everyone
if is_weekend:
    ticket_price += 3.00

print(f"Category: {category}")
print(f"Ticket price: ${ticket_price:.2f}")

# --- Example 4.3: Number classification (nested) ---
num = -7
print(f"\nClassifying {num}:")

if num > 0:
    if num % 2 == 0:
        print(f"{num} is positive and even")
    else:
        print(f"{num} is positive and odd")
elif num < 0:
    if num % 2 == 0:
        print(f"{num} is negative and even")
    else:
        print(f"{num} is negative and odd")
else:
    print(f"{num} is zero (neither positive nor negative)")

# ── REFACTORING: Flattening nested ifs ────────────────────────────────────
# Deeply nested code is often called "arrow code" because of its shape.
# You can often flatten it into an elif chain.

print("\n--- Nested vs Flat ---")

# NESTED (harder to read):
x = 15
if x > 0:
    if x > 10:
        if x > 100:
            print("  Nested: x is greater than 100")
        else:
            print("  Nested: x is between 11 and 100")
    else:
        print("  Nested: x is between 1 and 10")
else:
    print("  Nested: x is 0 or negative")

# FLAT (same logic, much clearer):
if x > 100:
    print("  Flat: x is greater than 100")
elif x > 10:
    print("  Flat: x is between 11 and 100")
elif x > 0:
    print("  Flat: x is between 1 and 10")
else:
    print("  Flat: x is 0 or negative")


# ════════════════════════════════════════════════════════════════════════════
# SECTION 5: TERNARY (CONDITIONAL) EXPRESSION
# ════════════════════════════════════════════════════════════════════════════
# A one-line shorthand for simple if-else decisions.
#
# SYNTAX:
#   value_if_true if condition else value_if_false
#
# This is an EXPRESSION (it produces a value), not a statement.
# You can use it anywhere you would use a value: in assignments,
# function calls, print statements, etc.
#
# REAL-WORLD ANALOGY:
# "I'll bring a jacket if it's cold, otherwise sunglasses."
# It's a quick, one-line decision with two outcomes.
#
# WHEN TO USE: Simple, clear, two-way decisions.
# WHEN NOT TO USE: Complex conditions that hurt readability.
# ════════════════════════════════════════════════════════════════════════════

print("\n\n=== SECTION 5: TERNARY EXPRESSION ===")

# --- Example 5.1: Basic ternary ---
age = 20
status = "adult" if age >= 18 else "minor"
print(f"Age {age}: {status}")

# Equivalent if-else (more verbose):
# if age >= 18:
#     status = "adult"
# else:
#     status = "minor"

# --- Example 5.2: Even/odd in one line ---
number = 42
parity = "even" if number % 2 == 0 else "odd"
print(f"{number} is {parity}")

# --- Example 5.3: Inside a print statement ---
score = 85
print(f"Result: {'PASS' if score >= 60 else 'FAIL'}")

# --- Example 5.4: Choosing a value ---
temperature = -5
feels_like = "freezing" if temperature < 0 else "okay"
print(f"{temperature}C feels {feels_like}")

# --- Example 5.5: Ternary in a list comprehension ---
numbers = [1, -2, 3, -4, 5, -6]
abs_values = [n if n >= 0 else -n for n in numbers]
print(f"Original:  {numbers}")
print(f"Absolute:  {abs_values}")

# --- Example 5.6: Nested ternary (AVOID THIS!) ---
# You CAN nest ternary expressions, but you SHOULD NOT:
x = 0
result = "positive" if x > 0 else ("negative" if x < 0 else "zero")
print(f"{x} is {result}")
# This is legal but hard to read. Use if-elif-else instead!

# --- Example 5.7: min/max without built-in ---
a, b = 15, 23
smaller = a if a < b else b
bigger = a if a > b else b
print(f"min({a}, {b}) = {smaller}")
print(f"max({a}, {b}) = {bigger}")


# ════════════════════════════════════════════════════════════════════════════
# SECTION 6: MATCH-CASE (Python 3.10+)
# ════════════════════════════════════════════════════════════════════════════
# Pattern matching -- a more elegant way to handle multiple conditions.
# Similar to "switch" in other languages, but MORE powerful.
#
# SYNTAX:
#   match value:
#       case pattern1:
#           code
#       case pattern2:
#           code
#       case _:
#           default code (underscore _ matches anything)
#
# REAL-WORLD ANALOGY:
# A vending machine:
#   Insert code A1 -> Get chips
#   Insert code B2 -> Get soda
#   Insert code C3 -> Get candy
#   Anything else  -> "Invalid code"
#
# REQUIRES: Python 3.10 or newer!
# ════════════════════════════════════════════════════════════════════════════

print("\n\n=== SECTION 6: MATCH-CASE ===")

# Check Python version first
python_version = sys.version_info
print(f"Python version: {python_version.major}.{python_version.minor}")

if python_version >= (3, 10):

    # --- Example 6.1: Basic match-case ---
    command = "start"
    print(f"\nCommand: '{command}'")

    match command:
        case "start":
            print("Starting the application...")
        case "stop":
            print("Stopping the application...")
        case "restart":
            print("Restarting the application...")
        case _:
            print(f"Unknown command: '{command}'")

    # --- Example 6.2: HTTP status codes ---
    status_code = 404
    print(f"\nHTTP Status: {status_code}")

    match status_code:
        case 200:
            print("OK - Request successful")
        case 301:
            print("Moved Permanently - Resource relocated")
        case 404:
            print("Not Found - Resource does not exist")
        case 500:
            print("Internal Server Error")
        case _:
            print(f"Other status: {status_code}")

    # --- Example 6.3: Multiple values in one case ---
    day = "Saturday"
    print(f"\nDay: {day}")

    match day:
        case "Monday" | "Tuesday" | "Wednesday" | "Thursday" | "Friday":
            print("It's a weekday. Time to work!")
        case "Saturday" | "Sunday":
            print("It's the weekend! Relax.")
        case _:
            print("That's not a valid day.")

    # --- Example 6.4: Matching with variables (capture patterns) ---
    point = (3, 0)
    print(f"\nPoint: {point}")

    match point:
        case (0, 0):
            print("Origin")
        case (x, 0):
            print(f"On the X-axis at x={x}")
        case (0, y):
            print(f"On the Y-axis at y={y}")
        case (x, y):
            print(f"Point at ({x}, {y})")

    # --- Example 6.5: Comparison with if-elif ---
    # The same HTTP example written as if-elif:
    print("\nSame logic with if-elif:")
    code = 404
    if code == 200:
        print("OK")
    elif code == 301:
        print("Moved")
    elif code == 404:
        print("Not Found")
    elif code == 500:
        print("Server Error")
    else:
        print(f"Other: {code}")
    # match-case is cleaner for value-based branching!

else:
    print("Match-case requires Python 3.10+.")
    print("Here is what the syntax looks like:\n")
    print("  match command:")
    print("      case 'start':")
    print("          print('Starting...')")
    print("      case 'stop':")
    print("          print('Stopping...')")
    print("      case _:")
    print("          print('Unknown command')")
    print("\nUpgrade Python to try it!")


# ════════════════════════════════════════════════════════════════════════════
# SECTION 7: COMMON PATTERNS
# ════════════════════════════════════════════════════════════════════════════
# Here are patterns you will use ALL THE TIME in real programs.
# ════════════════════════════════════════════════════════════════════════════

print("\n\n=== SECTION 7: COMMON PATTERNS ===")


# ── 7.1 Input Validation Loop ────────────────────────────────────────────
# Keep asking until the user gives valid input.
# We simulate this with a predefined list of inputs.
#
# REAL-WORLD ANALOGY:
# An ATM asking for your PIN. If you enter it wrong, it asks again.
# It does not crash -- it patiently waits for correct input.

print("\n--- Pattern: Input Validation Loop ---")

# Simulating user inputs (in a real program, use input())
simulated_inputs = ["abc", "-5", "0", "42"]
attempt = 0

for user_input in simulated_inputs:
    attempt += 1
    print(f"  Attempt {attempt}: User entered '{user_input}'")

    if user_input.isdigit() and int(user_input) > 0:
        print(f"  Valid positive number: {user_input}")
        break
    else:
        print("  Invalid! Please enter a positive number.")

# In a real program, you would write:
# while True:
#     user_input = input("Enter a positive number: ")
#     if user_input.isdigit() and int(user_input) > 0:
#         number = int(user_input)
#         break
#     print("Invalid input. Try again.")


# ── 7.2 Menu-Driven Program ──────────────────────────────────────────────
# Present options and act based on the user's choice.
#
# REAL-WORLD ANALOGY:
# The menu on an ATM screen: "1. Check balance, 2. Withdraw, 3. Deposit"

print("\n--- Pattern: Menu-Driven Program ---")


def show_menu():
    """Display the menu and process a choice."""
    print("\n  === Calculator Menu ===")
    print("  1. Add")
    print("  2. Subtract")
    print("  3. Multiply")
    print("  4. Quit")


def process_choice(choice, a, b):
    """Process the menu choice."""
    if choice == "1":
        print(f"  {a} + {b} = {a + b}")
    elif choice == "2":
        print(f"  {a} - {b} = {a - b}")
    elif choice == "3":
        print(f"  {a} * {b} = {a * b}")
    elif choice == "4":
        print("  Goodbye!")
    else:
        print(f"  Invalid choice: '{choice}'")


# Simulate a session
show_menu()
simulated_choices = ["1", "3", "5", "4"]
num_a, num_b = 10, 3

for choice in simulated_choices:
    print(f"\n  User chose: {choice}")
    process_choice(choice, num_a, num_b)
    if choice == "4":
        break


# ── 7.3 Guard Clauses (Early Return) ─────────────────────────────────────
# Instead of deeply nesting conditions, check for invalid cases FIRST
# and return early. This makes code much flatter and more readable.
#
# REAL-WORLD ANALOGY:
# A bouncer checking a list of requirements:
#   "No ticket? Go away."
#   "Under 18? Go away."
#   "Not on the list? Go away."
#   "OK, you can enter."
# Each check is a "guard" that filters out invalid cases.

print("\n--- Pattern: Guard Clauses ---")


# WITHOUT guard clauses (deeply nested, hard to read):
def calculate_discount_nested(price, member_level, coupon_code):
    """Calculate discount -- nested version (BAD)."""
    if price > 0:
        if member_level in ("gold", "silver", "bronze"):
            if coupon_code == "SAVE20":
                discount = price * 0.20
                return price - discount
            else:
                return price  # No valid coupon
        else:
            return price  # Not a member
    else:
        return 0  # Invalid price


# WITH guard clauses (flat, clean, readable):
def calculate_discount(price, member_level, coupon_code):
    """Calculate discount -- guard clause version (GOOD)."""
    if price <= 0:
        return 0  # Guard: invalid price

    if member_level not in ("gold", "silver", "bronze"):
        return price  # Guard: not a member

    if coupon_code != "SAVE20":
        return price  # Guard: no valid coupon

    # Happy path: all conditions met
    discount = price * 0.20
    return price - discount


# Test both (they give the same results)
test_cases = [
    (100, "gold", "SAVE20"),
    (100, "gold", "WRONG"),
    (100, "none", "SAVE20"),
    (-10, "gold", "SAVE20"),
]

for price, level, code in test_cases:
    result = calculate_discount(price, level, code)
    print(f"  price={price}, level={level}, code={code} "
          f"-> ${result:.2f}")


# ── 7.4 Chaining Conditions with and/or ──────────────────────────────────
# Combine multiple conditions into one if statement.

print("\n--- Pattern: Chaining Conditions ---")

# Example: Checking if a character is a vowel
char = 'e'
if char in 'aeiouAEIOU':
    print(f"  '{char}' is a vowel")

# Example: Range check with chained comparison
age = 25
if 18 <= age <= 65:
    print(f"  Age {age}: working age")

# Example: Multiple conditions with 'and'
temperature = 22
humidity = 45
if 18 <= temperature <= 28 and 30 <= humidity <= 60:
    print(f"  Comfortable: {temperature}C, {humidity}% humidity")

# Example: Multiple acceptable values with 'or'
file_ext = ".jpg"
if file_ext == ".jpg" or file_ext == ".png" or file_ext == ".gif":
    print(f"  '{file_ext}' is an image file")

# Cleaner version using 'in':
if file_ext in (".jpg", ".png", ".gif"):
    print(f"  '{file_ext}' is an image file (cleaner check)")

# Example: Complex real-world condition
is_admin = False
is_owner = True
is_moderator = False

if is_admin or is_owner or is_moderator:
    print("  You have permission to edit this post.")
else:
    print("  You do not have permission.")


# ════════════════════════════════════════════════════════════════════════════
# SECTION 8: THE pass STATEMENT
# ════════════════════════════════════════════════════════════════════════════
# 'pass' is a statement that does NOTHING. It is a placeholder.
#
# WHY DOES IT EXIST?
# Python requires at least one statement in every code block (after if,
# else, for, while, def, class, etc.). If you want an empty block,
# you MUST use 'pass' to avoid a SyntaxError.
#
# REAL-WORLD ANALOGY:
# Think of 'pass' like a "Reserved" sign on an empty table at a
# restaurant. The table is empty right now, but it is being held
# for future use.
#
# WHEN TO USE:
#   1. As a TODO placeholder while developing
#   2. In empty exception handlers (though this is usually bad practice)
#   3. In abstract base classes (methods to be implemented by subclasses)
#   4. When a condition requires no action but must be acknowledged
# ════════════════════════════════════════════════════════════════════════════

print("\n\n=== SECTION 8: pass STATEMENT ===")

# --- Example 8.1: Empty function placeholder ---


def future_feature():
    """This function will be implemented later."""
    pass  # TODO: implement data processing


# Without 'pass', this would cause a SyntaxError:
# def future_feature():
# ^--- IndentationError: expected an indented block

# --- Example 8.2: Empty class placeholder ---
class CustomError(Exception):
    """A custom error class to be defined later."""
    pass


# --- Example 8.3: Condition where no action is needed ---
status_codes = [200, 200, 404, 200, 500, 200]
errors = []

for code in status_codes:
    if code == 200:
        pass  # Success, nothing to do
    else:
        errors.append(code)

print(f"Error codes found: {errors}")  # [404, 500]

# --- Example 8.4: Skeleton of a program ---
# When planning a program, you can create the structure first:


def load_data():
    """Load data from file."""
    pass  # TODO: implement


def process_data():
    """Process the loaded data."""
    pass  # TODO: implement


def save_results():
    """Save results to file."""
    pass  # TODO: implement


# These functions exist and can be called without errors.
# They just do not do anything yet.
load_data()
process_data()
save_results()
print("Skeleton program ran without errors!")

# --- Example 8.5: pass vs ... (Ellipsis) ---
# In modern Python, you can also use ... (Ellipsis) as a placeholder:


def another_future_function():
    ...  # Same as pass, but some prefer this style


# Both are valid. 'pass' is more traditional, '...' is gaining popularity.
# Use whichever your team prefers. Both are clear signals of "nothing here yet."

# --- Example 8.6: When NOT to use pass ---
# Swallowing exceptions silently is usually a BAD idea:
#
#   try:
#       risky_operation()
#   except Exception:
#       pass  # BAD! You are hiding errors!
#
# Instead, at minimum log the error:
#   except Exception as e:
#       print(f"Error occurred: {e}")  # At least acknowledge it


# ════════════════════════════════════════════════════════════════════════════
# BONUS: COMBINING EVERYTHING
# ════════════════════════════════════════════════════════════════════════════
# Let's build a small, complete example that uses many conditional patterns.

print("\n\n=== BONUS: COMPLETE EXAMPLE ===")
print("--- Student Grade Report Generator ---\n")

students = [
    {"name": "Alice", "scores": [95, 88, 92, 97, 90]},
    {"name": "Bob", "scores": [72, 65, 78, 80, 71]},
    {"name": "Charlie", "scores": [45, 52, 48, 55, 40]},
    {"name": "Diana", "scores": [88, 91, 85, 89, 92]},
    {"name": "Eve", "scores": []},
]

for student in students:
    name = student["name"]
    scores = student["scores"]

    # Guard clause: skip students with no scores
    if not scores:
        print(f"  {name}: No scores available.")
        continue

    # Calculate average
    average = sum(scores) / len(scores)

    # Determine grade using if-elif-else
    if average >= 90:
        grade = "A"
        status = "Honor Roll"
    elif average >= 80:
        grade = "B"
        status = "Good Standing"
    elif average >= 70:
        grade = "C"
        status = "Satisfactory"
    elif average >= 60:
        grade = "D"
        status = "Needs Improvement"
    else:
        grade = "F"
        status = "Failing"

    # Ternary for pass/fail
    passed = "PASSED" if average >= 60 else "FAILED"

    # Display results
    highest = max(scores)
    lowest = min(scores)
    print(f"  {name}: Avg={average:.1f}, Grade={grade}, "
          f"{passed} ({status})")
    print(f"    Scores: {scores} "
          f"(High: {highest}, Low: {lowest})")


# ════════════════════════════════════════════════════════════════════════════
# SECTION 9: EXERCISES
# ════════════════════════════════════════════════════════════════════════════
# Try these exercises to test your understanding!
# Solutions are provided below each exercise.
# ════════════════════════════════════════════════════════════════════════════

print("\n\n" + "=" * 60)
print("EXERCISES")
print("=" * 60)

# --- Exercise 1 ---
# Write a program that classifies a number as:
# positive, negative, or zero.
# Then also print if it's even or odd (for non-zero numbers).

print("\n--- Exercise 1: Number classifier ---")
num = -4

if num > 0:
    parity = "even" if num % 2 == 0 else "odd"
    print(f"{num} is positive and {parity}")
elif num < 0:
    parity = "even" if num % 2 == 0 else "odd"
    print(f"{num} is negative and {parity}")
else:
    print(f"{num} is zero")

# --- Exercise 2 ---
# Write a simple tax calculator:
# Income <= $10,000  -> 0% tax
# Income <= $30,000  -> 10% tax
# Income <= $70,000  -> 20% tax
# Income > $70,000   -> 30% tax

print("\n--- Exercise 2: Tax calculator ---")
incomes = [8000, 25000, 55000, 100000]

for income in incomes:
    if income <= 10000:
        tax_rate = 0
    elif income <= 30000:
        tax_rate = 0.10
    elif income <= 70000:
        tax_rate = 0.20
    else:
        tax_rate = 0.30

    tax = income * tax_rate
    net = income - tax
    print(f"  Income: ${income:>7,} | Tax rate: {tax_rate:>3.0%} "
          f"| Tax: ${tax:>7,.0f} | Net: ${net:>7,.0f}")

# --- Exercise 3 ---
# Build a simple fizzbuzz:
# For numbers 1 to 20:
#   - Divisible by 3 AND 5: print "FizzBuzz"
#   - Divisible by 3 only: print "Fizz"
#   - Divisible by 5 only: print "Buzz"
#   - Otherwise: print the number

print("\n--- Exercise 3: FizzBuzz ---")
results = []
for i in range(1, 21):
    if i % 3 == 0 and i % 5 == 0:
        results.append("FizzBuzz")
    elif i % 3 == 0:
        results.append("Fizz")
    elif i % 5 == 0:
        results.append("Buzz")
    else:
        results.append(str(i))

print(", ".join(results))

# --- Exercise 4 ---
# Rock, Paper, Scissors game logic.
# Given player1 and player2 choices, determine the winner.

print("\n--- Exercise 4: Rock Paper Scissors ---")


def determine_winner(p1, p2):
    """Determine the winner of Rock Paper Scissors."""
    if p1 == p2:
        return "It's a tie!"

    if ((p1 == "rock" and p2 == "scissors")
            or (p1 == "scissors" and p2 == "paper")
            or (p1 == "paper" and p2 == "rock")):
        return "Player 1 wins!"
    else:
        return "Player 2 wins!"


games = [
    ("rock", "scissors"),
    ("paper", "rock"),
    ("scissors", "scissors"),
    ("paper", "scissors"),
]

for p1, p2 in games:
    result = determine_winner(p1, p2)
    print(f"  {p1:>8s} vs {p2:<8s} -> {result}")

# --- Exercise 5 ---
# Write a function that takes a month number (1-12) and returns
# the season. Use match-case if available, otherwise if-elif.

print("\n--- Exercise 5: Month to season ---")


def get_season(month):
    """Return the season for a given month number."""
    if month in (3, 4, 5):
        return "Spring"
    elif month in (6, 7, 8):
        return "Summer"
    elif month in (9, 10, 11):
        return "Autumn"
    elif month in (12, 1, 2):
        return "Winter"
    else:
        return "Invalid month"


for m in range(1, 13):
    print(f"  Month {m:>2}: {get_season(m)}")

# Also test invalid input
print(f"  Month 13: {get_season(13)}")


print("\n" + "=" * 60)
print("End of 10_conditionals.py -- You made it!")
print("=" * 60)
