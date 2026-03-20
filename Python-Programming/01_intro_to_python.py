import dis
import sys
import platform
import keyword
import math

# ============================================================================
#                       INTRODUCTION TO PYTHON
# ============================================================================
# Welcome to Python! This file is a comprehensive beginner's guide to the
# Python programming language. Whether you have zero experience or you're
# coming from another language, this lesson covers everything you need to
# know to get started.
#
# HOW TO USE THIS FILE:
# ---------------------
# 1. Read the comments carefully -- they explain each concept in detail.
# 2. Run this file:  python 07_intro_to_python.py
# 3. Study the output and compare it with the code.
# 4. Modify the examples and re-run to experiment.
# 5. Complete the exercises at the end.
#
# REAL-WORLD ANALOGY:
# Think of learning Python like learning to drive a car. Before you hit
# the highway, you need to know what a car IS, how to start the engine,
# what the pedals do, and what the road signs mean. This lesson is your
# "driver's education" for Python.
# ============================================================================


# ════════════════════════════════════════════════════════════════════════════
#                        1. WHAT IS PYTHON?
# ════════════════════════════════════════════════════════════════════════════
# Python is a high-level, interpreted, general-purpose programming language
# created by Guido van Rossum. The first version was released in 1991.
#
# KEY FACTS:
# ----------
# - Created by: Guido van Rossum (Netherlands)
# - First released: February 1991
# - Named after: Monty Python's Flying Circus (a British comedy show),
#   NOT the snake! Guido was reading scripts from the show while developing
#   the language and thought "Python" was a fun, short name.
# - Current major version: Python 3 (Python 2 was retired in 2020)
# - Philosophy: "There should be one -- and preferably only one -- obvious
#   way to do it." (from The Zen of Python)
#
# A BRIEF HISTORY:
# ----------------
# 1989 - Guido starts working on Python as a hobby project during
#         Christmas vacation. He wanted a language that was easy to
#         read and fun to use.
# 1991 - Python 0.9.0 released. Already had classes, exception handling,
#         functions, and core data types like list, dict, and str.
# 2000 - Python 2.0 released. Added list comprehensions and garbage
#         collection.
# 2008 - Python 3.0 released. A major redesign that was NOT backward
#         compatible with Python 2. This caused a long transition period.
# 2020 - Python 2 officially retired (no more updates or security fixes).
# 2024 - Python 3.12+ is the modern standard.
#
# WHY IS PYTHON SO POPULAR?
# -------------------------
# 1. READABLE SYNTAX: Python looks almost like English. Compare:
#      Python:  if age >= 18: print("You can vote")
#      Java:    if (age >= 18) { System.out.println("You can vote"); }
#      C:       if (age >= 18) { printf("You can vote\n"); }
#
# 2. BEGINNER FRIENDLY: Fewer symbols, no semicolons, no braces for blocks.
#
# 3. MASSIVE ECOSYSTEM: Over 500,000 packages on PyPI (Python Package
#    Index) for nearly any task imaginable.
#
# 4. VERSATILE: Used in web dev, data science, AI, automation, games,
#    desktop apps, embedded systems, and more.
#
# 5. HUGE COMMUNITY: Millions of developers, endless tutorials, active
#    Stack Overflow answers, and friendly forums.
#
# 6. USED BY TOP COMPANIES: Google, Netflix, Instagram, Spotify, NASA,
#    Dropbox, Reddit, and many more use Python extensively.
#
# WHERE IS PYTHON USED? (Real examples)
# --------------------------------------
# WEB DEVELOPMENT:
#   - Instagram's backend is built with Django (a Python web framework)
#   - Reddit was originally written in Python
#   - Pinterest uses Python for their backend services
#   - Frameworks: Django, Flask, FastAPI
#
# DATA SCIENCE & ANALYTICS:
#   - Pandas for data manipulation (think Excel on steroids)
#   - NumPy for numerical computing
#   - Matplotlib/Seaborn for visualization (graphs and charts)
#   - Jupyter Notebooks for interactive data exploration
#
# ARTIFICIAL INTELLIGENCE & MACHINE LEARNING:
#   - TensorFlow (Google) and PyTorch (Meta) are Python-based
#   - ChatGPT and other AI models are trained using Python tools
#   - scikit-learn for traditional ML algorithms
#   - OpenCV for computer vision
#
# AUTOMATION & SCRIPTING:
#   - Automating file organization, renaming, backups
#   - Web scraping (Beautiful Soup, Scrapy, Selenium)
#   - Automating spreadsheet tasks
#   - System administration scripts
#
# GAME DEVELOPMENT:
#   - Pygame for 2D games
#   - Civilization IV used Python for game logic
#   - Eve Online uses Python (Stackless Python) for their servers
#
# SCIENTIFIC COMPUTING:
#   - NASA uses Python for space mission analysis
#   - CERN uses Python in particle physics research
#   - SciPy for scientific algorithms
#
# FINANCE:
#   - Quantitative trading algorithms
#   - Risk analysis and modeling
#   - JPMorgan's Athena platform uses Python
# ════════════════════════════════════════════════════════════════════════════

# Let's verify what Python version you're running right now:
print("=" * 70)
print("SECTION 1: WHAT IS PYTHON?")
print("=" * 70)

print(f"You are running Python version: {sys.version}")
print(f"Python version info: {sys.version_info.major}.{sys.version_info.minor}")
print(f"Your platform: {platform.system()} {platform.release()}")
print(f"Your machine: {platform.machine()}")

# Fun fact: You can see Python's philosophy by importing "this":
# (Uncomment the next line to see The Zen of Python)
# import this


# ════════════════════════════════════════════════════════════════════════════
#                     2. INSTALLING PYTHON
# ════════════════════════════════════════════════════════════════════════════
# If you're reading this file and running it, Python is already installed!
# But here's how installation works on different systems for reference.
#
# WINDOWS:
# --------
# 1. Go to https://www.python.org/downloads/
# 2. Download the latest Python 3.x installer
# 3. IMPORTANT: Check the box "Add Python to PATH" during installation!
#    (If you miss this step, you won't be able to run python from the
#    command line without extra configuration.)
# 4. Click "Install Now"
# 5. Open Command Prompt (cmd) and type: python --version
#
# macOS:
# ------
# Option A: Download from python.org (same as Windows steps 1-2)
# Option B: Use Homebrew (recommended for developers):
#   1. Install Homebrew: /bin/bash -c "$(curl -fsSL ...)"
#   2. Run: brew install python
#   3. Verify: python3 --version
#
# NOTE: macOS comes with Python pre-installed, but it may be an older
# version. Always install the latest Python 3.x separately.
#
# Linux (Ubuntu/Debian):
# ----------------------
# Python is usually pre-installed. To install or update:
#   sudo apt update
#   sudo apt install python3 python3-pip
#   python3 --version
#
# CHECKING YOUR VERSION:
# ----------------------
# Open your terminal/command prompt and run:
#   python --version     (or python3 --version on Mac/Linux)
#   pip --version        (pip is Python's package manager)
#
# REAL-WORLD ANALOGY:
# Installing Python is like installing a kitchen in your house.
# The Python interpreter is the stove (it "cooks" your code).
# pip is like a delivery service that brings you extra ingredients
# (third-party packages/libraries).
# PATH is like your address -- your computer needs to know WHERE
# Python is installed so it can find it when you type "python".
# ════════════════════════════════════════════════════════════════════════════

print("\n" + "=" * 70)
print("SECTION 2: INSTALLATION CHECK")
print("=" * 70)

print(f"Python executable location: {sys.executable}")
print("Python path entries (first 3):")
for i, path in enumerate(sys.path[:3]):
    print(f"  [{i}] {path}")


# ════════════════════════════════════════════════════════════════════════════
#                 3. PYTHON SHELL (REPL) vs SCRIPT MODE
# ════════════════════════════════════════════════════════════════════════════
# There are TWO main ways to run Python code:
#
# MODE 1: INTERACTIVE SHELL (REPL)
# ---------------------------------
# REPL stands for: Read - Evaluate - Print - Loop
#   - Read: Python reads what you type
#   - Evaluate: Python runs (evaluates) it
#   - Print: Python shows the result
#   - Loop: Python waits for your next input
#
# To start the REPL, open your terminal and type: python (or python3)
# You'll see something like:
#
#   Python 3.12.0 (main, Oct  2 2023, 00:00:00)
#   >>> _
#
# The >>> is the "prompt" -- it means Python is ready for your input.
#
# Example REPL session:
#   >>> 2 + 3
#   5
#   >>> "hello" + " " + "world"
#   'hello world'
#   >>> name = "Alice"
#   >>> print(f"Hello, {name}!")
#   Hello, Alice!
#   >>> exit()
#
# WHEN TO USE THE REPL:
#   - Quick calculations (use Python as a calculator!)
#   - Testing small snippets of code
#   - Exploring how a function works
#   - Learning and experimenting
#
# MODE 2: SCRIPT MODE
# --------------------
# Write your code in a .py file and run it all at once.
# This file (07_intro_to_python.py) IS a script!
#
# To run a script:
#   python my_script.py
#   python3 my_script.py    (on Mac/Linux)
#
# WHEN TO USE SCRIPTS:
#   - Writing real programs
#   - Code you want to save and reuse
#   - Code longer than a few lines
#   - Sharing code with others
#
# KEY DIFFERENCE:
#   In the REPL, expressions automatically display their result:
#     >>> 2 + 3     <-- automatically shows 5
#
#   In a script, you need print() to see output:
#     2 + 3         <-- this runs but shows NOTHING
#     print(2 + 3)  <-- this shows 5
#
# REAL-WORLD ANALOGY:
# The REPL is like having a conversation with Python -- you say
# something, Python responds immediately. Script mode is like
# writing a letter -- you write everything first, then "send" it
# (run it) all at once.
# ════════════════════════════════════════════════════════════════════════════

print("\n" + "=" * 70)
print("SECTION 3: REPL vs SCRIPT MODE")
print("=" * 70)

# In script mode, we must use print() to see results.
# These lines DO compute but produce NO visible output:
2 + 3           # This computes 5 but nobody sees it
"hello"         # This creates a string but nobody sees it
10 * 20         # This computes 200 but nobody sees it

# To see output in a script, you MUST use print():
print("In a script, you need print() to see output:")
print(f"  2 + 3 = {2 + 3}")
print(f"  10 * 20 = {10 * 20}")
print(f"  'hello' + ' world' = {'hello' + ' world'}")

# The REPL would show these automatically without print().
# This is a very common beginner confusion!

# You can simulate REPL-like behavior with Python's code module:
print("\nSimulating a REPL session:")
expressions = ["2 + 3", "'hello' + ' world'", "len('Python')", "7 ** 2"]
for expr in expressions:
    result = eval(expr)
    print(f"  >>> {expr}")
    print(f"  {result}")


# ════════════════════════════════════════════════════════════════════════════
#                     4. PYTHON IDEs AND EDITORS
# ════════════════════════════════════════════════════════════════════════════
# An IDE (Integrated Development Environment) is a software application
# that helps you write code more efficiently. Think of it as your
# "workshop" for building programs.
#
# REAL-WORLD ANALOGY:
# You COULD write code in Notepad (like building furniture with just a
# hammer), but an IDE gives you power tools -- syntax highlighting,
# auto-completion, debugging, and more.
#
# POPULAR CHOICES:
#
# 1. VS CODE (Visual Studio Code) - FREE
#    Website: https://code.visualstudio.com/
#    Pros:
#      + Lightweight and fast
#      + Huge extension marketplace (Python extension is excellent)
#      + Built-in terminal
#      + Git integration
#      + Works for many languages, not just Python
#      + Most popular editor in the world (by surveys)
#    Cons:
#      - Requires installing the Python extension separately
#      - Not Python-specific, so some features need configuration
#    Best for: Most developers (beginners to professionals)
#
# 2. PYCHARM - FREE Community Edition / Paid Professional
#    Website: https://www.jetbrains.com/pycharm/
#    Pros:
#      + Specifically designed for Python
#      + Powerful debugger and profiler
#      + Excellent code analysis and refactoring
#      + Built-in database tools (Professional edition)
#      + Virtual environment management
#    Cons:
#      - Heavier on system resources (slower to start)
#      - Can be overwhelming for beginners (too many features)
#      - Professional edition costs money
#    Best for: Serious Python developers, large projects
#
# 3. JUPYTER NOTEBOOK - FREE
#    Website: https://jupyter.org/
#    Pros:
#      + Interactive: run code cell by cell
#      + Inline visualizations (graphs appear right in the notebook)
#      + Mix code with formatted text (Markdown)
#      + Perfect for data science and learning
#      + Share notebooks easily (.ipynb files)
#    Cons:
#      - Not great for large software projects
#      - Version control is tricky with notebook files
#      - Can encourage messy code organization
#    Best for: Data science, research, learning, presentations
#
# 4. IDLE - FREE (comes with Python)
#    Pros:
#      + Already installed with Python (no setup needed!)
#      + Simple interface
#      + Has a built-in REPL
#    Cons:
#      - Very basic features
#      - No modern editor features (limited auto-complete)
#      - Looks outdated
#    Best for: Absolute beginners who want zero setup
#
# 5. OTHER OPTIONS:
#    - Sublime Text: Fast, lightweight, great for quick edits
#    - Vim/Neovim: Terminal-based, very powerful but steep learning curve
#    - Thonny: Designed for beginners, great for learning
#    - Spyder: Popular in scientific Python community
#    - Google Colab: Free Jupyter in the cloud (colab.research.google.com)
#
# RECOMMENDATION FOR BEGINNERS:
# Start with VS Code + Python extension. It's free, fast, widely used,
# and will grow with you from beginner to professional.
# ════════════════════════════════════════════════════════════════════════════

print("\n" + "=" * 70)
print("SECTION 4: IDEs AND EDITORS")
print("=" * 70)

ides = {
    "VS Code": {"type": "Editor + Extensions", "cost": "Free"},
    "PyCharm": {"type": "Full IDE", "cost": "Free CE / Paid Pro"},
    "Jupyter": {"type": "Notebook", "cost": "Free"},
    "IDLE": {"type": "Basic IDE", "cost": "Free (bundled)"},
    "Thonny": {"type": "Beginner IDE", "cost": "Free"},
}

print(f"{'IDE':<12} {'Type':<22} {'Cost':<20}")
print("-" * 54)
for name, info in ides.items():
    print(f"{name:<12} {info['type']:<22} {info['cost']:<20}")

print("\nTip: Start with VS Code for the best beginner experience!")


# ════════════════════════════════════════════════════════════════════════════
#                   5. HOW PYTHON RUNS YOUR CODE
# ════════════════════════════════════════════════════════════════════════════
# Python is an INTERPRETED language. But what does that mean?
#
# COMPILED vs INTERPRETED:
# ------------------------
# COMPILED languages (C, C++, Rust, Go):
#   1. You write source code (.c file)
#   2. A compiler translates ALL the code into machine code (.exe file)
#   3. You run the compiled machine code
#   4. The computer executes machine code directly (very fast!)
#   Analogy: Like translating an entire book from French to English
#            BEFORE anyone reads it.
#
# INTERPRETED languages (Python, JavaScript, Ruby):
#   1. You write source code (.py file)
#   2. An interpreter reads and executes the code LINE BY LINE
#   3. No separate compilation step
#   4. Slower than compiled, but more flexible
#   Analogy: Like having a live translator who translates each
#            sentence as the speaker says it.
#
# PYTHON'S ACTUAL PROCESS (slightly more nuanced):
# -------------------------------------------------
# When you run: python my_script.py
#   Step 1: Python's parser reads your .py file
#   Step 2: It compiles it to BYTECODE (.pyc files in __pycache__/)
#   Step 3: The Python Virtual Machine (PVM) executes the bytecode
#
# So Python is technically "compiled to bytecode, then interpreted."
# But for beginners, just think of it as "interpreted" -- your code
# runs line by line from top to bottom.
#
# WHY DOES THIS MATTER?
# ---------------------
# 1. Errors happen AT RUNTIME: Python won't catch a bug on line 100
#    until it actually tries to execute line 100.
#
# 2. Top-to-bottom execution: Code on line 10 runs BEFORE line 20.
#    You can't use a variable before you define it.
#
# 3. Speed: Python is slower than C/C++ for raw computation, but
#    fast enough for most tasks. When speed matters, Python can call
#    C libraries (NumPy does this).
#
# REAL-WORLD ANALOGY:
# Compiled = A chef prepares the entire meal, then serves it all at once.
# Interpreted = A chef prepares and serves each dish one at a time.
# ════════════════════════════════════════════════════════════════════════════

print("\n" + "=" * 70)
print("SECTION 5: HOW PYTHON RUNS CODE")
print("=" * 70)

# Python executes code from top to bottom, line by line.
# Let's demonstrate this:

print("Line 1 executes first")
print("Line 2 executes second")
print("Line 3 executes third")

# Notice how the output appears in order!
# This is fundamental to understanding any program.

# Let's see the bytecode compilation in action:
print(f"\nPython implementation: {platform.python_implementation()}")
print(f"Python compiler: {platform.python_compiler()}")

# You can actually SEE the bytecode Python generates!
# The 'dis' module disassembles Python code into bytecode:
print("\nBytecode for 'x = 2 + 3':")
dis.dis("x = 2 + 3")

# See those instructions? That's what Python actually executes!
# LOAD_CONST, BINARY_OP, STORE_NAME -- these are bytecode instructions.

print("\nBytecode for 'print(\"hello\")':")
dis.dis("print('hello')")


# ════════════════════════════════════════════════════════════════════════════
#                   6. YOUR FIRST PYTHON PROGRAM
# ════════════════════════════════════════════════════════════════════════════
# Every programming journey starts with "Hello, World!" -- a tradition
# dating back to the 1978 book "The C Programming Language" by
# Brian Kernighan and Dennis Ritchie.
#
# In Python, it's beautifully simple:
#   print("Hello, World!")
#
# Compare this to other languages:
#
# Java:
#   public class HelloWorld {
#       public static void main(String[] args) {
#           System.out.println("Hello, World!");
#       }
#   }
#
# C:
#   #include <stdio.h>
#   int main() {
#       printf("Hello, World!\n");
#       return 0;
#   }
#
# Python wins on simplicity! One line vs. five or six.
#
# REAL-WORLD ANALOGY:
# print() is like a megaphone -- it takes whatever you give it and
# broadcasts it to the screen (standard output).
# ════════════════════════════════════════════════════════════════════════════

print("\n" + "=" * 70)
print("SECTION 6: YOUR FIRST PROGRAM")
print("=" * 70)

# --- Example 6.1: The classic Hello World ---
print("\n--- Example 6.1: Hello World ---")
print("Hello, World!")

# --- Example 6.2: print() with different data types ---
print("\n--- Example 6.2: print() with different types ---")
print("A string")        # Text (string)
print(42)                # Integer (whole number)
print(3.14)              # Float (decimal number)
print(True)              # Boolean (True or False)

# --- Example 6.3: print() with multiple arguments ---
print("\n--- Example 6.3: Multiple arguments ---")
print("My name is", "Alice", "and I am", 25, "years old")
# print() automatically puts spaces between arguments

# --- Example 6.4: print() with sep and end parameters ---
print("\n--- Example 6.4: sep and end parameters ---")
print("2025", "03", "19", sep="-")     # Custom separator
print("Loading", end="")               # No newline at end
print("...", end="")
print(" Done!")

# --- Example 6.5: Comments ---
print("\n--- Example 6.5: Comments ---")
# This is a single-line comment. Python ignores it completely.
# Comments start with # and go until the end of the line.

# Use comments to:
# 1. Explain WHY your code does something (not WHAT it does)
# 2. Leave notes for yourself or other developers
# 3. Temporarily disable code (called "commenting out")

x = 10  # You can also put comments at the end of a line

# Python does NOT have multi-line comments like /* ... */ in C/Java.
# Instead, use multiple # lines:
# This is
# a multi-line
# comment in Python

# Or use a multi-line string (triple quotes) as a documentation comment:
"""
This is sometimes used as a multi-line comment.
Technically, it's a string that isn't assigned to anything,
so Python creates and immediately discards it.

When placed at the start of a function, class, or module,
it becomes a "docstring" (documentation string).
"""

print("Comments don't appear in output -- they're for humans only!")
print(f"But x is still {x} (the comment after it didn't affect it)")

# --- Example 6.6: Basic math ---
print("\n--- Example 6.6: Python as a Calculator ---")
print(f"Addition:       5 + 3 = {5 + 3}")
print(f"Subtraction:    10 - 4 = {10 - 4}")
print(f"Multiplication: 6 * 7 = {6 * 7}")
print(f"Division:       15 / 4 = {15 / 4}")        # Always returns float
print(f"Floor Division: 15 // 4 = {15 // 4}")       # Rounds down
print(f"Modulo:         15 % 4 = {15 % 4}")         # Remainder
print(f"Exponent:       2 ** 10 = {2 ** 10}")       # 2 to the power of 10
print(f"Square root:    sqrt(144) = {math.sqrt(144)}")


# ════════════════════════════════════════════════════════════════════════════
#                   7. PYTHON SYNTAX RULES
# ════════════════════════════════════════════════════════════════════════════
# Every language has grammar rules. Python's "grammar" is called SYNTAX.
# If you break these rules, you get a SyntaxError and your code won't run.
#
# REAL-WORLD ANALOGY:
# Syntax is like grammar in English. "I am happy" is correct grammar.
# "happy am I" might be understood but sounds wrong. "am happy I" is
# confusing and might not be understood at all.
#
# RULE 1: INDENTATION MATTERS (This is Python's #1 unique feature!)
# -----------------------------------------------------------------
# Most languages use braces {} to group code blocks.
# Python uses INDENTATION (spaces at the beginning of a line).
#
# CORRECT:
#   if True:
#       print("indented with 4 spaces")  # This is inside the if block
#
# WRONG:
#   if True:
#   print("not indented")  # IndentationError!
#
# CONVENTION: Use 4 spaces per indentation level (not tabs).
# Most editors can be configured to insert 4 spaces when you press Tab.
#
# RULE 2: CASE SENSITIVITY
# -------------------------
# Python treats uppercase and lowercase as DIFFERENT.
#   name = "Alice"
#   Name = "Bob"
#   NAME = "Charlie"
# These are THREE different variables!
#
# print() works, but Print() and PRINT() do NOT.
#
# RULE 3: LINE ENDINGS
# ---------------------
# Each statement goes on its own line (no semicolons needed).
# You CAN use semicolons to put multiple statements on one line,
# but this is discouraged (bad style):
#   x = 1; y = 2; z = 3  # Legal but ugly
#
# RULE 4: LINE CONTINUATION
# --------------------------
# If a line is too long, you can continue it:
# Method 1: Backslash (\)
#   total = 1 + 2 + 3 + \
#           4 + 5 + 6
# Method 2: Parentheses (preferred)
#   total = (1 + 2 + 3 +
#            4 + 5 + 6)
#
# RULE 5: NAMING CONVENTIONS
# ---------------------------
# Variables and functions: snake_case (lowercase with underscores)
#   my_variable = 10
#   calculate_total()
#
# Classes: PascalCase (capitalize each word, no underscores)
#   MyClass
#   StudentRecord
#
# Constants: UPPER_SNAKE_CASE
#   MAX_SIZE = 100
#   PI = 3.14159
#
# Private (internal): prefix with underscore
#   _internal_value = 42
#   _helper_function()
#
# RESERVED WORDS (Keywords):
# You CANNOT use these as variable names:
# ════════════════════════════════════════════════════════════════════════════

print("\n" + "=" * 70)
print("SECTION 7: PYTHON SYNTAX RULES")
print("=" * 70)

# --- Example 7.1: Indentation ---
print("\n--- Example 7.1: Indentation ---")
temperature = 25
if temperature > 20:
    print("It's warm outside!")          # 4 spaces = inside the if
    print("Maybe wear a t-shirt.")       # Also inside the if
print("This line runs regardless.")      # No indentation = outside

# Nested indentation:
print("\nNested indentation example:")
for i in range(3):                       # First level (4 spaces)
    if i % 2 == 0:                       # Second level (8 spaces)
        print(f"  {i} is even")          # Third level (12 spaces)
    else:
        print(f"  {i} is odd")

# --- Example 7.2: Case sensitivity ---
print("\n--- Example 7.2: Case Sensitivity ---")
name = "Alice"
Name = "Bob"
NAME = "Charlie"
print(f"name = {name}")    # Alice
print(f"Name = {Name}")    # Bob
print(f"NAME = {NAME}")    # Charlie
print("These are three DIFFERENT variables!")

# --- Example 7.3: Python keywords (reserved words) ---
print("\n--- Example 7.3: Python Keywords ---")
python_keywords = keyword.kwlist
print(f"Python has {len(python_keywords)} keywords:")
# Print keywords in a nice grid
for i in range(0, len(python_keywords), 5):
    row = python_keywords[i:i + 5]
    print("  " + ", ".join(f"{kw:<10}" for kw in row))

print("\nYou CANNOT use any of these as variable names!")
# For example, this would cause an error:
# class = "Math"      # SyntaxError! 'class' is a keyword
# for = 10            # SyntaxError! 'for' is a keyword
# True = False        # SyntaxError! 'True' is a keyword

# --- Example 7.4: Line continuation ---
print("\n--- Example 7.4: Long Lines ---")
# Method 1: Backslash continuation
total = 1 + 2 + 3 + \
        4 + 5 + 6
print(f"Backslash continuation: {total}")

# Method 2: Parentheses (preferred)
total = (1 + 2 + 3 +
         4 + 5 + 6)
print(f"Parentheses continuation: {total}")

# Method 3: Implicit continuation in brackets
my_list = [
    "apple",
    "banana",
    "cherry",
    "date",
]
print(f"List with implicit continuation: {my_list}")


# ════════════════════════════════════════════════════════════════════════════
#                   8. PEP 8 STYLE GUIDE BASICS
# ════════════════════════════════════════════════════════════════════════════
# PEP 8 is Python's official style guide. PEP stands for "Python
# Enhancement Proposal." PEP 8 was written by Guido van Rossum himself.
#
# Full document: https://peps.python.org/pep-0008/
#
# WHY FOLLOW A STYLE GUIDE?
# --------------------------
# "Code is read much more often than it is written." - Guido van Rossum
# Consistent style makes code easier to read, maintain, and collaborate on.
#
# REAL-WORLD ANALOGY:
# PEP 8 is like a dress code for your code. You CAN wear pajamas to
# a job interview, but following the dress code shows professionalism
# and makes a better impression.
#
# KEY PEP 8 RULES:
#
# 1. INDENTATION: 4 spaces per level (NOT tabs)
#
# 2. LINE LENGTH: Maximum 79 characters (some teams use 100 or 120)
#
# 3. BLANK LINES:
#    - 2 blank lines before/after top-level functions and classes
#    - 1 blank line between methods inside a class
#
# 4. IMPORTS: Always at the top of the file, one per line
#    GOOD:
#      import os
#      import sys
#    BAD:
#      import os, sys
#
# 5. SPACES AROUND OPERATORS:
#    GOOD: x = 1 + 2
#    BAD:  x=1+2
#
# 6. NO SPACES INSIDE BRACKETS:
#    GOOD: my_list[0]
#    BAD:  my_list[ 0 ]
#
# 7. NAMING:
#    functions_and_variables: snake_case
#    ClassNames: PascalCase
#    CONSTANTS: UPPER_CASE
#    _private: leading underscore
#
# 8. COMPARISONS:
#    GOOD: if x is None:     (use 'is' for None, True, False)
#    BAD:  if x == None:
#
# 9. BOOLEAN CHECKS:
#    GOOD: if my_list:       (empty list is falsy)
#    BAD:  if len(my_list) > 0:
#
# TOOLS TO CHECK PEP 8 COMPLIANCE:
#   - flake8: pip install flake8 && flake8 my_file.py
#   - black: pip install black && black my_file.py (auto-formats!)
#   - pylint: pip install pylint && pylint my_file.py
# ════════════════════════════════════════════════════════════════════════════

print("\n" + "=" * 70)
print("SECTION 8: PEP 8 STYLE GUIDE")
print("=" * 70)

# --- Example 8.1: Good vs bad style ---
print("\n--- Example 8.1: Good vs Bad Style ---")

# GOOD style (PEP 8 compliant):
user_name = "Alice"
user_age = 25
is_student = True

if user_age >= 18 and is_student:
    print(f"{user_name} is an adult student")

# BAD style (same logic, harder to read):
# userName="Alice";userAge=25;isStudent=True
# if(userAge>=18 and isStudent):print(userName+" is an adult student")

print("Good style is readable. Bad style is confusing.")

# --- Example 8.2: Import style ---
print("\n--- Example 8.2: Import Organization ---")
print("Imports should be at the top of the file, grouped:")
print("  1. Standard library imports (os, sys, math)")
print("  2. Third-party imports (numpy, pandas, requests)")
print("  3. Local imports (your own modules)")
print("  Each group separated by a blank line.")

# --- Example 8.3: Whitespace ---
print("\n--- Example 8.3: Whitespace Rules ---")
# Good whitespace:
x = 5
y = x * 2 + 1
my_list = [1, 2, 3]
my_dict = {"key": "value"}
result = my_list[0]

print(f"x = {x}, y = {y}")
print(f"my_list = {my_list}")
print(f"my_dict = {my_dict}")
print(f"result = {result}")


# ════════════════════════════════════════════════════════════════════════════
#                   9. PYTHON 2 vs PYTHON 3
# ════════════════════════════════════════════════════════════════════════════
# Python 2 was retired on January 1, 2020. You should ALWAYS use Python 3.
# However, you might encounter Python 2 code in older projects, so it
# helps to know the key differences.
#
# DIFFERENCE 1: print
#   Python 2: print "Hello"     (print is a statement)
#   Python 3: print("Hello")    (print is a function)
#
# DIFFERENCE 2: Integer division
#   Python 2: 5 / 2 = 2         (integer division by default!)
#   Python 3: 5 / 2 = 2.5       (true division)
#   Python 3: 5 // 2 = 2        (floor division when you want it)
#
# DIFFERENCE 3: Input
#   Python 2: raw_input("Name: ")  (gets string input)
#             input("Expr: ")      (evaluates the input -- dangerous!)
#   Python 3: input("Name: ")      (always returns a string, safe)
#
# DIFFERENCE 4: Unicode
#   Python 2: Strings are bytes by default. u"hello" for Unicode.
#   Python 3: Strings are Unicode by default. b"hello" for bytes.
#
# DIFFERENCE 5: range()
#   Python 2: range(10) returns a list. xrange(10) returns an iterator.
#   Python 3: range(10) returns an iterator (memory efficient).
#
# BOTTOM LINE: Use Python 3. Period. Don't learn Python 2.
# If you find old Python 2 code, tools like "2to3" can help convert it.
# ════════════════════════════════════════════════════════════════════════════

print("\n" + "=" * 70)
print("SECTION 9: PYTHON 2 vs PYTHON 3")
print("=" * 70)

# Let's demonstrate Python 3 features that differ from Python 2:
print("\n--- Key Python 3 Behaviors ---")

# Division:
print(f"5 / 2 = {5 / 2}")     # 2.5 (true division in Python 3)
print(f"5 // 2 = {5 // 2}")   # 2 (floor division)

# range() returns an iterator, not a list:
r = range(5)
print(f"\nrange(5) = {r}")
print(f"type(range(5)) = {type(r)}")
print(f"list(range(5)) = {list(r)}")

# print is a function with useful parameters:
print("\nprint() is a function in Python 3:")
print("a", "b", "c", sep=" -> ")
print("no newline", end=" | ")
print("same line!")

# Unicode strings by default:
text = "Hello, D\u00fcnya!"  # Dunya with umlaut
print(f"\nUnicode string: {text}")
print(f"Length: {len(text)}")


# ════════════════════════════════════════════════════════════════════════════
#                 10. HOW TO READ ERROR MESSAGES
# ════════════════════════════════════════════════════════════════════════════
# Errors are NOT your enemy -- they're Python trying to HELP you!
# Every error message tells you:
#   1. WHAT went wrong (the error type)
#   2. WHERE it went wrong (file name and line number)
#   3. WHY it went wrong (the description)
#
# REAL-WORLD ANALOGY:
# Error messages are like a GPS saying "Wrong turn! You need to go back
# to Main Street." They tell you exactly what went wrong and where.
# Beginners often panic when they see errors, but experienced developers
# see them as helpful clues.
#
# HOW TO READ A TRACEBACK:
# -----------------------
# When an error occurs, Python shows a "traceback" (also called
# a "stack trace"). Read it from BOTTOM to TOP:
#
#   Traceback (most recent call last):
#     File "my_script.py", line 5, in <module>
#       result = 10 / 0
#   ZeroDivisionError: division by zero
#
# Reading bottom to top:
#   1. ZeroDivisionError: division by zero  <-- WHAT went wrong
#   2. result = 10 / 0                      <-- the actual code line
#   3. line 5                               <-- WHERE (line number)
#   4. File "my_script.py"                  <-- WHICH file
#
# COMMON ERROR TYPES:
# ════════════════════════════════════════════════════════════════════════════

print("\n" + "=" * 70)
print("SECTION 10: READING ERROR MESSAGES")
print("=" * 70)

# We'll intentionally trigger errors and catch them to show what
# they look like. In real code, you'd fix these errors, not catch them!

# --- Example 10.1: SyntaxError ---
print("\n--- Example 10.1: SyntaxError ---")
print("SyntaxError = You broke Python's grammar rules.")
print("Common causes:")
print("  - Missing colon after if/for/while/def")
print("  - Mismatched parentheses or quotes")
print("  - Using = instead of == in comparisons (in wrong contexts)")
print("  - Invalid variable names")
print()
# We can't demonstrate a SyntaxError at runtime because it happens
# BEFORE the code runs. But here's what one looks like:
print("Example SyntaxError message:")
print('  File "script.py", line 3')
print("    if x == 5")
print("             ^")
print("  SyntaxError: expected ':'")
print()
print("Fix: Add the missing colon -> if x == 5:")

# --- Example 10.2: NameError ---
print("\n--- Example 10.2: NameError ---")
print("NameError = You used a name that Python doesn't recognize.")
try:
    # Use eval to trigger a NameError without a flake8 F821 warning
    result = eval("undefined_variable") + 1
except NameError as e:
    print(f"  Caught: NameError: {e}")
    print("  Fix: Define the variable before using it,")
    print("       or check for typos in the variable name.")

# Common NameError causes:
print("\nCommon causes:")
print("  - Typo in variable name (e.g., 'pritn' instead of 'print')")
print("  - Using variable before defining it")
print("  - Forgetting to import a module")

# --- Example 10.3: TypeError ---
print("\n--- Example 10.3: TypeError ---")
print("TypeError = You used the wrong TYPE of data.")
try:
    result = "hello" + 5
except TypeError as e:
    print(f"  Caught: TypeError: {e}")
    print('  Fix: Convert types -> "hello" + str(5)')

try:
    result = len(42)
except TypeError as e:
    print(f"  Caught: TypeError: {e}")
    print("  Fix: len() works on sequences, not numbers.")

# --- Example 10.4: ValueError ---
print("\n--- Example 10.4: ValueError ---")
print("ValueError = Right type, but wrong value.")
try:
    number = int("hello")
except ValueError as e:
    print(f"  Caught: ValueError: {e}")
    print('  Fix: "hello" is not a valid number string.')

try:
    number = int("3.14")
except ValueError as e:
    print(f"  Caught: ValueError: {e}")
    print("  Fix: Use float() first, then int() -> int(float('3.14'))")

# --- Example 10.5: ZeroDivisionError ---
print("\n--- Example 10.5: ZeroDivisionError ---")
print("ZeroDivisionError = You tried to divide by zero.")
try:
    result = 10 / 0
except ZeroDivisionError as e:
    print(f"  Caught: ZeroDivisionError: {e}")
    print("  Fix: Check that your divisor is not zero before dividing.")

# --- Example 10.6: IndexError ---
print("\n--- Example 10.6: IndexError ---")
print("IndexError = You tried to access a list index that doesn't exist.")
try:
    my_list = [10, 20, 30]
    value = my_list[5]
except IndexError as e:
    print(f"  Caught: IndexError: {e}")
    print("  Fix: List has 3 items (indices 0, 1, 2), not index 5.")

# --- Example 10.7: Debugging tips ---
print("\n--- Debugging Tips for Beginners ---")
tips = [
    "1. Read the error message from BOTTOM to TOP",
    "2. Look at the LINE NUMBER -- that's where the problem is",
    "3. Google the error message (it's what pros do too!)",
    "4. Add print() statements to check variable values",
    "5. Simplify: comment out code until the error disappears",
    "6. Check for typos (most common beginner mistake!)",
    "7. Make sure your indentation is consistent (spaces, not tabs)",
    "8. Ask for help: Stack Overflow, Reddit r/learnpython, forums",
]
for tip in tips:
    print(f"  {tip}")


# ╔═══════════════════════════════════════════════════════════════════════════╗
# ║                         EXERCISES                                       ║
# ╚═══════════════════════════════════════════════════════════════════════════╝


# ╔═══════════════════════════════════════════════════════════════════════════╗
# ║ EXERCISE 1 - Hello, Python!                                            ║
# ║                                                                         ║
# ║ Write a program that prints the following EXACTLY:                      ║
# ║   Line 1: "Hello, Python!"                                             ║
# ║   Line 2: "I am learning to code."                                     ║
# ║   Line 3: "Python version: X.Y.Z" (using sys.version_info)             ║
# ║   Line 4: "Today's date: 2026-03-19" (hardcoded is fine)               ║
# ║                                                                         ║
# ║ HINT: Use sys.version_info.major, .minor, .micro for the version.      ║
# ╚═══════════════════════════════════════════════════════════════════════════╝

print("\n" + "=" * 70)
print("EXERCISE 1 SOLUTION")
print("=" * 70)

print("Hello, Python!")
print("I am learning to code.")
v = sys.version_info
print(f"Python version: {v.major}.{v.minor}.{v.micro}")
print("Today's date: 2026-03-19")


# ╔═══════════════════════════════════════════════════════════════════════════╗
# ║ EXERCISE 2 - Calculator                                                ║
# ║                                                                         ║
# ║ Given two numbers a=17 and b=5, print ALL of these operations:          ║
# ║   - Addition (a + b)                                                    ║
# ║   - Subtraction (a - b)                                                 ║
# ║   - Multiplication (a * b)                                              ║
# ║   - Division (a / b) -- show the decimal result                         ║
# ║   - Floor Division (a // b) -- whole number only                        ║
# ║   - Modulo (a % b) -- the remainder                                     ║
# ║   - Exponent (a ** b) -- a raised to the power of b                     ║
# ║                                                                         ║
# ║ Format each line as: "17 + 5 = 22"                                     ║
# ╚═══════════════════════════════════════════════════════════════════════════╝

print("\n" + "=" * 70)
print("EXERCISE 2 SOLUTION")
print("=" * 70)

a = 17
b = 5
print(f"{a} + {b} = {a + b}")
print(f"{a} - {b} = {a - b}")
print(f"{a} * {b} = {a * b}")
print(f"{a} / {b} = {a / b}")
print(f"{a} // {b} = {a // b}")
print(f"{a} % {b} = {a % b}")
print(f"{a} ** {b} = {a ** b}")


# ╔═══════════════════════════════════════════════════════════════════════════╗
# ║ EXERCISE 3 - Error Detective                                           ║
# ║                                                                         ║
# ║ The following code snippets each have an error. For each one,           ║
# ║ identify: (a) the error type, (b) what's wrong, (c) how to fix it.     ║
# ║                                                                         ║
# ║ Snippet 1:  print("Hello)                                              ║
# ║ Snippet 2:  x = 10 / 0                                                 ║
# ║ Snippet 3:  my_list = [1, 2, 3]; print(my_list[3])                     ║
# ║ Snippet 4:  int("abc")                                                 ║
# ║ Snippet 5:  "age: " + 25                                               ║
# ║                                                                         ║
# ║ Write code that catches each error and prints its type and message.     ║
# ╚═══════════════════════════════════════════════════════════════════════════╝

print("\n" + "=" * 70)
print("EXERCISE 3 SOLUTION")
print("=" * 70)

# Snippet 1: SyntaxError (can't be caught at runtime, explained instead)
print("Snippet 1: print(\"Hello)  -- missing closing quote")
print("  Error: SyntaxError: unterminated string literal")
print("  Fix:   print(\"Hello\")")

# Snippet 2: ZeroDivisionError
print("\nSnippet 2: x = 10 / 0")
try:
    x = 10 / 0
except ZeroDivisionError as e:
    print(f"  Error: {type(e).__name__}: {e}")
    print("  Fix:   Check divisor is not zero")

# Snippet 3: IndexError
print("\nSnippet 3: my_list = [1, 2, 3]; print(my_list[3])")
try:
    my_list = [1, 2, 3]
    print(my_list[3])
except IndexError as e:
    print(f"  Error: {type(e).__name__}: {e}")
    print("  Fix:   Use index 0, 1, or 2 (max index = len - 1)")

# Snippet 4: ValueError
print("\nSnippet 4: int(\"abc\")")
try:
    int("abc")
except ValueError as e:
    print(f"  Error: {type(e).__name__}: {e}")
    print("  Fix:   Only pass numeric strings to int()")

# Snippet 5: TypeError
print("\nSnippet 5: \"age: \" + 25")
try:
    result = "age: " + 25
except TypeError as e:
    print(f"  Error: {type(e).__name__}: {e}")
    print("  Fix:   \"age: \" + str(25)  or  f\"age: {25}\"")


# ╔═══════════════════════════════════════════════════════════════════════════╗
# ║ EXERCISE 4 - System Information                                         ║
# ║                                                                         ║
# ║ Write a program that prints:                                            ║
# ║   1. Python version                                                     ║
# ║   2. Operating system name                                              ║
# ║   3. Platform details                                                   ║
# ║   4. Number of Python keywords                                          ║
# ║   5. All keywords sorted alphabetically (5 per line)                    ║
# ║                                                                         ║
# ║ HINT: Use sys, platform, and keyword modules.                           ║
# ╚═══════════════════════════════════════════════════════════════════════════╝

print("\n" + "=" * 70)
print("EXERCISE 4 SOLUTION")
print("=" * 70)

print(f"1. Python version: {sys.version.split()[0]}")
print(f"2. OS name: {platform.system()}")
print(f"3. Platform: {platform.platform()}")
print(f"4. Number of keywords: {len(keyword.kwlist)}")
print("5. All keywords (sorted):")
sorted_kw = sorted(keyword.kwlist)
for i in range(0, len(sorted_kw), 5):
    chunk = sorted_kw[i:i + 5]
    print("   " + "  ".join(f"{k:<10}" for k in chunk))


# ╔═══════════════════════════════════════════════════════════════════════════╗
# ║ EXERCISE 5 - PEP 8 Style Fixer                                         ║
# ║                                                                         ║
# ║ The following variables are named with BAD style. Create properly       ║
# ║ named versions following PEP 8 conventions, assign them the same        ║
# ║ values, and print each one.                                             ║
# ║                                                                         ║
# ║ Bad names:                                                              ║
# ║   MyName = "Alice"           (should be snake_case for variables)       ║
# ║   USERAGE = 25               (this looks like a constant)              ║
# ║   calculateTotal = True      (camelCase is not Pythonic)               ║
# ║   MAX = 100                  (too vague for a constant)                 ║
# ║   x = "Computer Science"    (too short, not descriptive)               ║
# ║                                                                         ║
# ║ Fix each name and print: "old_name -> new_name = value"                ║
# ╚═══════════════════════════════════════════════════════════════════════════╝

print("\n" + "=" * 70)
print("EXERCISE 5 SOLUTION")
print("=" * 70)

# Fixed variable names following PEP 8:
my_name = "Alice"
print(f"MyName -> my_name = {my_name}")

user_age = 25
print(f"USERAGE -> user_age = {user_age}")

calculate_total = True
print(f"calculateTotal -> calculate_total = {calculate_total}")

MAX_CONNECTIONS = 100
print(f"MAX -> MAX_CONNECTIONS = {MAX_CONNECTIONS}")

field_of_study = "Computer Science"
print(f"x -> field_of_study = {field_of_study}")

print("\nKey PEP 8 naming rules:")
print("  - Variables/functions: snake_case")
print("  - Classes: PascalCase")
print("  - Constants: UPPER_SNAKE_CASE")
print("  - Be descriptive! 'field_of_study' beats 'x'")

print("\n" + "=" * 70)
print("END OF LESSON 07: INTRODUCTION TO PYTHON")
print("=" * 70)
print("Congratulations! You now understand:")
print("  - What Python is and where it's used")
print("  - How to install and run Python")
print("  - REPL vs Script mode")
print("  - How Python executes code")
print("  - Basic syntax rules and PEP 8 style")
print("  - How to read error messages")
print("\nNext lesson: 08_data_types_variables.py")
print("  -> Variables, integers, floats, strings, booleans, and more!")
