import math

# ============================================================================
#                           LOOPS IN PYTHON
# ============================================================================
# Loops allow us to execute a block of code repeatedly.
# Python has two main loop types: "for" and "while".
#
# WHY DO LOOPS MATTER?
# --------------------
# Imagine you need to print "Hello" 1000 times. Without loops, you would
# need 1000 lines of code! Loops let you do this in just 2 lines.
# Loops are one of the most fundamental concepts in ALL programming
# languages -- mastering them opens the door to everything else.
#
# REAL-WORLD ANALOGY:
# Think of a loop like an assembly line in a factory. Each item on the
# conveyor belt goes through the SAME set of steps. The machine doesn't
# care whether it's processing item #1 or item #1000 -- it repeats the
# same actions until the belt is empty.
# ============================================================================


# ────────────────────────────────────────────────────────────────────────────
# 1. FOR LOOP
# ────────────────────────────────────────────────────────────────────────────
# A for loop iterates over a sequence (list, string, range, etc.)
#
# Syntax:
#   for variable in sequence:
#       code block
#
# HOW IT WORKS (step by step):
#   1. Python takes the FIRST item from the sequence
#   2. Assigns it to the variable
#   3. Executes the indented code block
#   4. Goes back and takes the NEXT item
#   5. Repeats until there are no more items
#
# IMPORTANT FOR BEGINNERS:
#   - The variable name after "for" can be ANYTHING you choose
#   - The indented block (4 spaces) is the code that repeats
#   - Python uses indentation (not braces {}) to define code blocks

# --- Example 1.1: Iterating over a range ---
# range(start, stop, step) generates numbers from start up to
# (not including) stop.
# If only one argument is given, it starts from 0.
#
# BEGINNER TIP: range() does NOT include the stop value!
#   range(5) gives you 0, 1, 2, 3, 4  (five numbers, but NOT 5 itself)
#   This is called "exclusive end" and is very common in programming.
#
# COMMON MISTAKE: Expecting range(5) to produce 1,2,3,4,5
#   It actually produces 0,1,2,3,4. If you want 1 to 5, use range(1, 6).

print("=== Example 1.1: range() ===")
for i in range(5):          # 0, 1, 2, 3, 4
    print(i, end=" ")
print()  # newline

for i in range(2, 8):       # 2, 3, 4, 5, 6, 7
    print(i, end=" ")
print()

for i in range(0, 20, 3):   # 0, 3, 6, 9, 12, 15, 18  (step=3)
    print(i, end=" ")
print()

for i in range(10, 0, -2):  # 10, 8, 6, 4, 2  (counting down)
    print(i, end=" ")
print()

# You can also do this with: reversed(range(2, 11, 2))
# which reads more naturally as "reversed even numbers from 2 to 10"
print("Reversed range alternative:", end=" ")
for i in reversed(range(2, 11, 2)):
    print(i, end=" ")
print()


# --- Example 1.2: Iterating over a list ---
# You can loop over ANY iterable in Python -- lists, strings, tuples, etc.
# The variable name should describe what each item IS.
# Good: "for fruit in fruits"   Bad: "for x in fruits"
print("\n=== Example 1.2: Iterating over a list ===")
fruits = ["apple", "banana", "cherry", "date"]
for fruit in fruits:
    print(f"I like {fruit}")

# BONUS: Iterating over a string (each character is one item)
print("\n--- Iterating over a string ---")
for letter in "Python":
    print(letter, end="-")
print()
# Output: P-y-t-h-o-n-

# COMMON MISTAKE: Modifying a list while looping over it
# DON'T do this:
#   for fruit in fruits:
#       if fruit == "banana":
#           fruits.remove(fruit)   # This can skip items or cause errors!
#
# INSTEAD, create a new list:
#   fruits = [f for f in fruits if f != "banana"]


# --- Example 1.3: enumerate() - getting index + value ---
# enumerate() gives you both the index and the element at the same time.
#
# WHY DOES THIS MATTER?
# Sometimes you need to know WHERE you are in the list, not just what
# the current item is. For example: "Item #1: apple, Item #2: banana"
#
# WITHOUT enumerate, beginners often do this (it works but is not Pythonic):
#   for i in range(len(colors)):
#       print(f"Index {i}: {colors[i]}")
#
# WITH enumerate (cleaner, more readable, more Pythonic):
print("\n=== Example 1.3: enumerate() ===")
colors = ["red", "green", "blue"]
for index, color in enumerate(colors):
    print(f"Index {index}: {color}")

# You can also start the index from a custom number:
for index, color in enumerate(colors, start=1):
    print(f"Color #{index}: {color}")

# REAL-WORLD USE: Displaying a numbered menu
print("\n--- Numbered menu example ---")
menu_items = ["Pizza", "Burger", "Salad", "Pasta"]
for num, item in enumerate(menu_items, start=1):
    print(f"  {num}. {item}")


# --- Example 1.4: Nested for loops ---
# A loop inside another loop. The inner loop runs completely for each
# iteration of the outer loop.
#
# REAL-WORLD ANALOGY:
# Think of a clock: the minute hand (inner loop) goes around 60 times
# for every 1 move of the hour hand (outer loop).
#
# PERFORMANCE WARNING: Nested loops multiply! A loop of 100 inside a
# loop of 100 = 10,000 iterations. Three nested loops of 100 = 1,000,000!
print("\n=== Example 1.4: Nested loops - Multiplication table ===")
for i in range(1, 4):
    for j in range(1, 4):
        print(f"{i} x {j} = {i*j}", end="   ")
    print()  # new row

# EXTRA EXAMPLE: Nested loop to create a grid of coordinates
print("\n--- Grid coordinates ---")
for row in range(3):
    for col in range(3):
        print(f"({row},{col})", end=" ")
    print()


# --- Example 1.5: Iterating over a dictionary ---
# You can loop over dictionary keys, values, or both (items).
# This is VERY common in real-world Python code.
print("\n=== Example 1.5: Looping over a dictionary ===")
ages = {"Alice": 25, "Bob": 30, "Charlie": 35}

# Loop over keys (default behavior)
print("Keys:")
for name in ages:
    print(f"  {name}")

# Loop over key-value pairs using .items()
print("Key-value pairs:")
for name, age in ages.items():
    print(f"  {name} is {age} years old")

# You can also do: for age in ages.values():  (just values)


# ────────────────────────────────────────────────────────────────────────────
# 2. WHILE LOOP
# ────────────────────────────────────────────────────────────────────────────
# A while loop repeats AS LONG AS the condition is True.
# Be careful: if the condition never becomes False, you get an infinite loop!
#
# Syntax:
#   while condition:
#       code block
#
# WHEN TO USE WHILE vs FOR:
# - Use FOR when you know in advance how many times to loop
#   (e.g., "do this 10 times", "process each item in a list")
# - Use WHILE when you don't know how many times -- you're waiting
#   for some condition to become true
#   (e.g., "keep asking until the user types 'quit'")
#
# REAL-WORLD ANALOGY:
# A "for" loop is like reading every page of a book (you know how many).
# A "while" loop is like stirring soup until it boils (you don't know when).

# --- Example 2.1: Basic while loop ---
print("\n=== Example 2.1: Basic while loop ===")
count = 0
while count < 5:
    print(f"count = {count}")
    count += 1          # IMPORTANT: update the variable to avoid infinite loop

# COMMON MISTAKE: Forgetting to update the loop variable!
# If you forget "count += 1", count stays 0 forever, and the loop
# never ends. You'd have to press Ctrl+C to stop the program.

# --- Example 2.2: User-controlled while loop ---
# This pattern keeps asking until a condition is met.
# (Commented out so the file can run non-interactively)
#
# password = ""
# while password != "python123":
#     password = input("Enter password: ")
# print("Access granted!")

# --- Example 2.2b: While loop with a flag variable ---
# Sometimes it's cleaner to use a boolean flag to control the loop.
print("\n=== Example 2.2b: While with a flag ===")
found = False
numbers_to_search = [4, 7, 2, 9, 11, 3]
index = 0
while not found and index < len(numbers_to_search):
    if numbers_to_search[index] == 9:
        found = True
        print(f"Found 9 at index {index}!")
    index += 1
if not found:
    print("9 was not found.")


# --- Example 2.3: Summing until a sentinel value ---
# A "sentinel" is a special value that signals "stop here."
# This is a very common pattern in real-world data processing.
print("\n=== Example 2.3: Sum with sentinel ===")
numbers = [10, 20, 30, -1, 50, 60]   # simulating input; -1 is the sentinel
total = 0
index = 0
while index < len(numbers):
    if numbers[index] == -1:
        break                          # stop when we see -1
    total += numbers[index]
    index += 1
print(f"Sum before sentinel: {total}")  # 60


# --- Example 2.4: While loop with else ---
# Just like for-else, the else block runs if the loop finished normally
# (without hitting a break statement).
print("\n=== Example 2.4: While-else ===")
attempts = 0
max_attempts = 3
# Simulating: trying to connect to a server
while attempts < max_attempts:
    attempts += 1
    print(f"  Attempt {attempts}...")
    # In real code, you might try a network connection here
    # if connected: break
else:
    # This runs because we never called "break"
    print(f"  Failed after {max_attempts} attempts.")


# ────────────────────────────────────────────────────────────────────────────
# 3. BREAK, CONTINUE, ELSE
# ────────────────────────────────────────────────────────────────────────────
#
# These are "loop control" statements that change the normal flow:
#
# break    -> immediately exits the loop (skips all remaining iterations)
# continue -> skips the rest of the current iteration, goes to next
# else     -> runs ONLY if the loop finished without hitting break
#
# REAL-WORLD ANALOGY:
# Imagine you're checking items on a conveyor belt:
# - break    = "Stop the belt! I found the defective item."
# - continue = "This item is fine, skip to the next one."
# - else     = "We checked everything and found no defects."

# --- Example 3.1: break ---
print("\n=== Example 3.1: break ===")
for num in range(1, 20):
    if num == 7:
        print("Found 7! Stopping.")
        break
    print(num, end=" ")
print()

# --- Example 3.2: continue ---
# Print only odd numbers
# HOW IT WORKS: When num is even, "continue" skips the print statement
# and jumps directly to the next iteration of the loop.
print("\n=== Example 3.2: continue (odd numbers only) ===")
for num in range(1, 11):
    if num % 2 == 0:
        continue             # skip even numbers
    print(num, end=" ")
print()

# You can also do this without continue:
#   for num in range(1, 11):
#       if num % 2 != 0:     # only print if odd
#           print(num, end=" ")
# Both approaches work; choose whichever reads better for your case.

# --- Example 3.3: for-else ---
# The else block runs only if the loop was NOT terminated by break.
#
# WHY IS THIS USEFUL?
# It's perfect for "search" patterns: loop through items looking for
# something, and if you don't find it, the else block handles that case.
print("\n=== Example 3.3: for-else ===")
search_list = [4, 8, 15, 16, 23, 42]
target = 15
for item in search_list:
    if item == target:
        print(f"Found {target}!")
        break
else:
    print(f"{target} not found in list.")

# Let's also try searching for something that's NOT there:
print("--- Searching for 99 ---")
target2 = 99
for item in search_list:
    if item == target2:
        print(f"Found {target2}!")
        break
else:
    # This WILL run because 99 is not in the list (no break occurred)
    print(f"{target2} not found in list.")


# ────────────────────────────────────────────────────────────────────────────
# 4. COMMON LOOP PATTERNS
# ────────────────────────────────────────────────────────────────────────────
# These patterns come up AGAIN and AGAIN in real programming.
# Learn them well -- they are the building blocks of most programs.

# --- Pattern 4.1: Accumulator ---
# Start with an initial value, then add to it in each iteration.
# Use case: totals, running sums, concatenating strings, etc.
print("\n=== Pattern 4.1: Accumulator ===")
nums = [3, 7, 2, 9, 4]
total = 0
for n in nums:
    total += n
print(f"Sum = {total}")

# You can also do this with the built-in sum() function:
print(f"Sum (using built-in) = {sum(nums)}")

# String accumulator example:
words = ["Hello", "beautiful", "world"]
sentence = ""
for word in words:
    sentence += word + " "
print(f"Sentence: {sentence.strip()}")

# You can also do this with: " ".join(words)
print(f"Sentence (using join): {' '.join(words)}")

# --- Pattern 4.2: Counter ---
# Count how many items match a condition.
print("\n=== Pattern 4.2: Counter ===")
text = "hello world"
vowel_count = 0
for ch in text:
    if ch in "aeiou":
        vowel_count += 1
print(f"Vowels in '{text}': {vowel_count}")

# You can also do this with sum() and a generator:
vowel_count_v2 = sum(1 for ch in text if ch in "aeiou")
print(f"Vowels (using sum): {vowel_count_v2}")

# --- Pattern 4.3: Building a new list ---
# Start with an empty list, then append items that meet some criteria.
print("\n=== Pattern 4.3: Building a list with loop ===")
squares = []
for i in range(1, 6):
    squares.append(i ** 2)
print(f"Squares: {squares}")

# --- Pattern 4.4: List comprehension (shortcut for Pattern 4.3) ---
# List comprehensions are one of Python's most beloved features.
# They let you create lists in a single, readable line.
#
# Syntax: [expression for variable in iterable]
# With filter: [expression for variable in iterable if condition]
#
# BEGINNER TIP: If the comprehension gets too long or complex,
# use a regular for loop instead. Readability matters more than brevity!
print("\n=== Pattern 4.4: List comprehension ===")
squares_v2 = [i ** 2 for i in range(1, 6)]
print(f"Squares (comprehension): {squares_v2}")

# With condition:
even_squares = [i ** 2 for i in range(1, 11) if i % 2 == 0]
print(f"Even squares: {even_squares}")

# Comprehension with transformation:
names = ["alice", "bob", "charlie"]
capitalized = [name.capitalize() for name in names]
print(f"Capitalized: {capitalized}")

# COMMON MISTAKE: Using list comprehension just for side effects
# DON'T: [print(x) for x in range(5)]   # Creates an unnecessary list!
# DO:    for x in range(5): print(x)     # This is the right way

# --- Pattern 4.5: Finding min/max manually ---
# Although Python has built-in min() and max(), knowing how to do this
# manually teaches you an important pattern used in many algorithms.
print("\n=== Pattern 4.5: Finding min/max manually ===")
values = [38, 12, 77, 5, 93, 44]
current_min = values[0]   # Start with the first item
current_max = values[0]
for val in values[1:]:    # Check the rest
    if val < current_min:
        current_min = val
    if val > current_max:
        current_max = val
print(f"Values: {values}")
print(f"Min = {current_min}, Max = {current_max}")

# --- Pattern 4.6: Early exit with flag ---
# Sometimes you want to check if ANY item meets a condition.
print("\n=== Pattern 4.6: Early exit with flag ===")
scores = [85, 92, 45, 78, 96]
has_failing = False
for score in scores:
    if score < 50:
        has_failing = True
        break               # No need to check the rest
print(f"Has a failing score? {has_failing}")

# You can also do this with the built-in any() function:
has_failing_v2 = any(score < 50 for score in scores)
print(f"Has failing (using any())? {has_failing_v2}")


# ────────────────────────────────────────────────────────────────────────────
# 5. zip() - ITERATING OVER MULTIPLE SEQUENCES IN PARALLEL
# ────────────────────────────────────────────────────────────────────────────
# zip() pairs up elements from two or more sequences, like a zipper on
# a jacket bringing two sides together.
#
# IMPORTANT: zip() stops at the SHORTEST sequence. If one list has 3
# items and another has 5, you only get 3 pairs.
# To include ALL items, use itertools.zip_longest() instead.
print("\n=== Example 5: zip() ===")
names = ["Alice", "Bob", "Charlie"]
scores = [85, 92, 78]
for name, score in zip(names, scores):
    print(f"{name} scored {score}")

# zip with three sequences:
print("\n--- zip with three lists ---")
subjects = ["Math", "Science", "English"]
for name, subject, score in zip(names, subjects, scores):
    print(f"{name} got {score} in {subject}")

# USEFUL TRICK: Creating a dictionary from two lists using zip
name_score_dict = dict(zip(names, scores))
print(f"Dict from zip: {name_score_dict}")

# WHAT HAPPENS WITH UNEQUAL LENGTHS:
short = [1, 2]
long = [10, 20, 30, 40]
print(f"zip unequal: {list(zip(short, long))}")  # [(1,10), (2,20)]
# The extra items (30, 40) are silently dropped!


# ────────────────────────────────────────────────────────────────────────────
# 6. USEFUL LOOP TECHNIQUES
# ────────────────────────────────────────────────────────────────────────────

# --- 6.1: Loop with index tracking (without enumerate) ---
# Sometimes beginners want to track the index manually.
# This works, but enumerate() is the Pythonic way (see section 1.3).
print("\n=== Example 6.1: Manual index tracking ===")
animals = ["cat", "dog", "bird"]
idx = 0
for animal in animals:
    print(f"  [{idx}] {animal}")
    idx += 1

# --- 6.2: Infinite loop with break ---
# Sometimes you WANT an infinite loop, but with a way to escape.
# This is common in game loops, servers, and menu-driven programs.
print("\n=== Example 6.2: Controlled infinite loop ===")
iteration = 0
while True:                  # This would run forever...
    iteration += 1
    if iteration > 3:
        break                # ...but we break out after 3 iterations
    print(f"  Iteration {iteration}")
print("  Loop ended safely.")

# --- 6.3: Walrus operator in while loops (Python 3.8+) ---
# The := operator assigns a value AND returns it at the same time.
# This is useful in while loops to avoid duplicating code.
print("\n=== Example 6.3: Walrus operator ===")
data = [1, 2, 3, 0, 4, 5]
index = 0
while (value := data[index]) != 0:
    print(f"  Processing: {value}")
    index += 1
print(f"  Stopped at index {index} (value was 0)")


# ============================================================================
#                           EXERCISES
# ============================================================================

# ╔═══════════════════════════════════════════════════════════════════════════╗
# ║ EXERCISE 1 - FizzBuzz                                                   ║
# ║                                                                         ║
# ║ Print numbers from 1 to 30.                                             ║
# ║ - If divisible by 3, print "Fizz" instead.                              ║
# ║ - If divisible by 5, print "Buzz" instead.                              ║
# ║ - If divisible by both 3 and 5, print "FizzBuzz" instead.               ║
# ║                                                                         ║
# ║ Expected first 15 lines:                                                ║
# ║ 1 2 Fizz 4 Buzz Fizz 7 8 Fizz Buzz 11 Fizz 13 14 FizzBuzz             ║
# ║                                                                         ║
# ║ WHY IS THIS FAMOUS?                                                     ║
# ║ FizzBuzz is one of the most common programming interview questions.      ║
# ║ It tests your understanding of loops, conditionals, and modulo (%).      ║
# ║                                                                         ║
# ║ KEY INSIGHT: The order of checks matters! You must check "both 3        ║
# ║ AND 5" FIRST. If you check "divisible by 3" first, you'd print          ║
# ║ "Fizz" for 15 and never reach the "FizzBuzz" check.                     ║
# ╚═══════════════════════════════════════════════════════════════════════════╝

print("\n=== EXERCISE 1 SOLUTION ===")
for i in range(1, 31):
    if i % 3 == 0 and i % 5 == 0:
        print("FizzBuzz", end=" ")
    elif i % 3 == 0:
        print("Fizz", end=" ")
    elif i % 5 == 0:
        print("Buzz", end=" ")
    else:
        print(i, end=" ")
print()

# ALTERNATIVE APPROACH: You can also check "i % 15 == 0" instead of
# "i % 3 == 0 and i % 5 == 0", because 15 is the least common multiple
# of 3 and 5. Both are correct.

# ANOTHER ALTERNATIVE using string building:
print("--- FizzBuzz alternative approach ---")
for i in range(1, 16):
    result = ""
    if i % 3 == 0:
        result += "Fizz"
    if i % 5 == 0:
        result += "Buzz"
    if not result:         # if result is still empty, use the number
        result = str(i)
    print(result, end=" ")
print()


# ╔═══════════════════════════════════════════════════════════════════════════╗
# ║ EXERCISE 2 - Pyramid Pattern                                            ║
# ║                                                                         ║
# ║ Print the following pattern using nested loops (height = 5):             ║
# ║     *                                                                    ║
# ║    ***                                                                   ║
# ║   *****                                                                  ║
# ║  *******                                                                 ║
# ║ *********                                                                ║
# ║                                                                         ║
# ║ HINT: For each row, think about:                                        ║
# ║   - How many spaces come before the stars? (decreasing)                  ║
# ║   - How many stars are in this row? (1, 3, 5, 7, 9 = odd numbers)       ║
# ╚═══════════════════════════════════════════════════════════════════════════╝

print("\n=== EXERCISE 2 SOLUTION ===")
height = 5
for row in range(1, height + 1):
    spaces = " " * (height - row)        # leading spaces decrease each row
    stars = "*" * (2 * row - 1)           # stars increase: 1, 3, 5, 7, 9
    print(spaces + stars)

# Let's trace through the logic for height=5:
# row=1: spaces=4, stars=1  -> "    *"
# row=2: spaces=3, stars=3  -> "   ***"
# row=3: spaces=2, stars=5  -> "  *****"
# row=4: spaces=1, stars=7  -> " *******"
# row=5: spaces=0, stars=9  -> "*********"

# BONUS: Inverted pyramid
print("\n--- Inverted pyramid ---")
for row in range(height, 0, -1):
    spaces = " " * (height - row)
    stars = "*" * (2 * row - 1)
    print(spaces + stars)


# ╔═══════════════════════════════════════════════════════════════════════════╗
# ║ EXERCISE 3 - Prime Number Checker                                       ║
# ║                                                                         ║
# ║ Print all prime numbers between 2 and 50.                               ║
# ║ A prime number is only divisible by 1 and itself.                        ║
# ║                                                                         ║
# ║ Hint: Use a for loop with for-else.                                     ║
# ║                                                                         ║
# ║ WHY sqrt? If a number n is NOT prime, at least one of its factors       ║
# ║ must be <= sqrt(n). For example, 36 = 6*6, so you only need to          ║
# ║ check divisors up to 6, not all the way to 36.                          ║
# ╚═══════════════════════════════════════════════════════════════════════════╝

print("\n=== EXERCISE 3 SOLUTION ===")
print("Primes between 2 and 50:")
for num in range(2, 51):
    for divisor in range(2, int(num ** 0.5) + 1):
        if num % divisor == 0:
            break                    # not prime
    else:
        print(num, end=" ")          # else runs only if no break occurred
print()

# ALTERNATIVE: Using a helper function (cleaner for larger programs)
print("\n--- Alternative: using a function ---")


def is_prime(n):
    """Check if n is a prime number."""
    if n < 2:
        return False
    for divisor in range(2, int(n ** 0.5) + 1):
        if n % divisor == 0:
            return False
    return True


primes = [n for n in range(2, 51) if is_prime(n)]
print(f"Primes: {primes}")


# ╔═══════════════════════════════════════════════════════════════════════════╗
# ║ EXERCISE 4 - Factorial Calculator                                       ║
# ║                                                                         ║
# ║ Calculate the factorial of 7 using a while loop.                         ║
# ║ Factorial: 7! = 7 x 6 x 5 x 4 x 3 x 2 x 1 = 5040                     ║
# ║                                                                         ║
# ║ WHAT IS A FACTORIAL?                                                     ║
# ║ It's the product of all positive integers up to n.                       ║
# ║ Used in: probability, combinations, permutations, and math.              ║
# ╚═══════════════════════════════════════════════════════════════════════════╝

print("\n=== EXERCISE 4 SOLUTION ===")
n = 7
factorial = 1
current = n
while current > 1:
    factorial *= current
    current -= 1
print(f"{n}! = {factorial}")

# You can also do this with a for loop:
factorial_v2 = 1
for i in range(1, n + 1):
    factorial_v2 *= i
print(f"{n}! (for loop) = {factorial_v2}")

# Or use the built-in math module (imported at the top):
print(f"{n}! (math.factorial) = {math.factorial(n)}")


# ╔═══════════════════════════════════════════════════════════════════════════╗
# ║ EXERCISE 5 - Collatz Conjecture                                         ║
# ║                                                                         ║
# ║ Start with any positive integer n.                                       ║
# ║ - If n is even, divide it by 2.                                          ║
# ║ - If n is odd, multiply by 3 and add 1.                                  ║
# ║ Repeat until n reaches 1. Count and print each step.                     ║
# ║                                                                         ║
# ║ Example for n=6: 6 -> 3 -> 10 -> 5 -> 16 -> 8 -> 4 -> 2 -> 1 (8 steps)║
# ║                                                                         ║
# ║ FUN FACT: Nobody has proven that this ALWAYS reaches 1 for every         ║
# ║ starting number. It's one of the great unsolved problems in math!        ║
# ╚═══════════════════════════════════════════════════════════════════════════╝

print("\n=== EXERCISE 5 SOLUTION ===")
n = 6
steps = 0
print(n, end="")
while n != 1:
    if n % 2 == 0:
        n = n // 2
    else:
        n = 3 * n + 1
    steps += 1
    print(f" -> {n}", end="")
print(f"\nTotal steps: {steps}")

# Let's also try with a larger number to see a longer sequence:
print("\n--- Collatz for n=27 ---")
n = 27
steps = 0
sequence = [n]
while n != 1:
    if n % 2 == 0:
        n = n // 2
    else:
        n = 3 * n + 1
    steps += 1
    sequence.append(n)
print(f"Starting from 27: {steps} steps")
print(f"Max value reached: {max(sequence)}")
print(f"First 10 values: {sequence[:10]}...")
