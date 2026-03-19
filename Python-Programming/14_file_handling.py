"""
===============================================================================
                    PYTHON DERSLERI - 15: FILE HANDLING
===============================================================================

This lesson covers everything you need to know about reading, writing, and
managing files in Python. Files allow your programs to PERSIST data — meaning
the data survives even after the program ends.

Topics Covered:
    1. Why File Handling?
    2. Opening and Closing Files
    3. Reading Files
    4. Writing Files
    5. Working with Paths
    6. Working with CSV
    7. Working with JSON
    8. Exception Handling During I/O
    9. Exercises

All examples use temporary files/directories so they run cleanly everywhere.
===============================================================================
"""

# =============================================================================
# IMPORTS
# =============================================================================
import os
import csv
import json
import tempfile
import shutil
from pathlib import Path

# We create a temporary directory that ALL examples will use.
# This keeps your real filesystem clean.
TEMP_DIR = tempfile.mkdtemp(prefix="python_lesson15_")
print(f"All examples will use temporary directory: {TEMP_DIR}\n")


# =============================================================================
# SECTION 1: WHY FILE HANDLING?
# =============================================================================
print("=" * 70)
print("SECTION 1: WHY FILE HANDLING?")
print("=" * 70)

# Think of it like a notebook:
#   - WRITING to a file = writing your thoughts in the notebook
#   - READING from a file = opening the notebook later and reading them back
#   - Without file handling, your program is like a conversation — once it
#     ends, everything said is forgotten.

# Why do we need files?
# 1. Saving user data (settings, preferences, game saves)
# 2. Logging (recording what the program did, for debugging)
# 3. Data exchange (sharing data between programs — CSV, JSON, XML)
# 4. Configuration (reading settings from a config file)
# 5. Reports (generating output files like invoices, summaries)

# There are TWO main types of files:
#
# TEXT FILES:
#   - Human-readable content (letters, numbers, symbols)
#   - Examples: .txt, .csv, .json, .py, .html
#   - Each line ends with a newline character (\n)
#
# BINARY FILES:
#   - NOT human-readable (raw bytes)
#   - Examples: .jpg, .png, .mp3, .pdf, .exe, .zip
#   - Must be opened in binary mode ('rb', 'wb')

print("Files let your program remember things after it stops running.")
print("Text files are human-readable; binary files store raw bytes.")
print()


# =============================================================================
# SECTION 2: OPENING AND CLOSING FILES
# =============================================================================
print("=" * 70)
print("SECTION 2: OPENING AND CLOSING FILES")
print("=" * 70)

# The open() function is the gateway to file handling.
# Syntax: open(filename, mode)
#
# MODES:
#   'r'  — Read (default). File must exist.
#   'w'  — Write. Creates file if missing. OVERWRITES if it exists!
#   'a'  — Append. Creates file if missing. Adds to end.
#   'x'  — Exclusive create. Fails if file already exists.
#   'b'  — Binary mode. Combine with others: 'rb', 'wb'.
#   '+'  — Read AND write. Combine: 'r+', 'w+'.
#
# Think of modes like opening a notebook:
#   'r' = open to READ (you can't write)
#   'w' = rip out all pages and start fresh (DANGEROUS!)
#   'a' = turn to the last page and keep writing
#   'x' = only open a BRAND NEW notebook (error if it exists)

# --- Example 2.1: The OLD way (manual close) ---
print("\n--- Example 2.1: Manual open/close ---")

filepath = os.path.join(TEMP_DIR, "example_2_1.txt")
f = open(filepath, 'w')
f.write("Hello, file handling!\n")
f.close()  # CRITICAL: you MUST close the file!
print(f"Wrote to {filepath}")

# Problem: if an error happens between open() and close(),
# the file never gets closed! This can corrupt data.

# --- Example 2.2: The PROPER way — the 'with' statement ---
print("\n--- Example 2.2: The 'with' statement (context manager) ---")

filepath = os.path.join(TEMP_DIR, "example_2_2.txt")
with open(filepath, 'w') as f:
    f.write("This is the proper way!\n")
    f.write("The file closes automatically.\n")
# f is automatically closed here, even if an error occurred inside 'with'!

print(f"Wrote to {filepath}")
print("File is now closed automatically. f.closed =", f.closed)

# WHY 'with' is better:
# 1. Auto-closes even if an exception is raised
# 2. Cleaner, shorter code
# 3. No risk of forgetting to close
# 4. It's the Pythonic way — ALWAYS USE THIS!

# --- Example 2.3: Different modes demonstration ---
print("\n--- Example 2.3: File modes ---")

test_file = os.path.join(TEMP_DIR, "modes_demo.txt")

# 'w' — create and write (overwrites if exists)
with open(test_file, 'w') as f:
    f.write("Line 1: Written with 'w' mode\n")

# 'a' — append to end
with open(test_file, 'a') as f:
    f.write("Line 2: Appended with 'a' mode\n")

# 'r' — read
with open(test_file, 'r') as f:
    content = f.read()
    print("File contents after write + append:")
    print(content)

# 'x' — exclusive create (fails if file exists)
new_file = os.path.join(TEMP_DIR, "brand_new_file.txt")
try:
    with open(new_file, 'x') as f:
        f.write("I am brand new!\n")
    print(f"Created new file: {new_file}")
except FileExistsError:
    print("File already exists! 'x' mode prevents overwriting.")

# Trying 'x' again on the same file — it will fail
try:
    with open(new_file, 'x') as f:
        f.write("Try again\n")
except FileExistsError:
    print("Second 'x' attempt failed — file already exists.")

print()


# =============================================================================
# SECTION 3: READING FILES
# =============================================================================
print("=" * 70)
print("SECTION 3: READING FILES")
print("=" * 70)

# First, let's create a sample file to read from.
sample_file = os.path.join(TEMP_DIR, "sample_read.txt")
with open(sample_file, 'w') as f:
    f.write("Line 1: Python is amazing\n")
    f.write("Line 2: File handling is powerful\n")
    f.write("Line 3: Practice makes perfect\n")
    f.write("Line 4: Keep coding every day\n")
    f.write("Line 5: You're doing great!\n")

# --- Example 3.1: read() — read the ENTIRE file as one string ---
print("\n--- Example 3.1: read() — entire file as one string ---")

with open(sample_file, 'r') as f:
    content = f.read()
    print("Type:", type(content))
    print("Content:")
    print(content)
    # Note: the file cursor is now at the END.
    # Reading again would return an empty string!
    second_read = f.read()
    print(f"Second read returns: '{second_read}' (empty — cursor at end)")

# --- Example 3.2: read(n) — read specific number of characters ---
print("\n--- Example 3.2: read(n) — specific number of characters ---")

with open(sample_file, 'r') as f:
    first_10 = f.read(10)
    next_10 = f.read(10)
    print(f"First 10 chars: '{first_10}'")
    print(f"Next 10 chars:  '{next_10}'")
    # Each call continues from where the last one stopped.

# --- Example 3.3: readline() — read one line at a time ---
print("\n--- Example 3.3: readline() — one line at a time ---")

with open(sample_file, 'r') as f:
    line1 = f.readline()
    line2 = f.readline()
    print(f"Line 1: {line1}", end="")  # line already has \n
    print(f"Line 2: {line2}", end="")
    # Note: readline() includes the \n character!
    print(f"Does line1 end with newline? {line1.endswith(chr(10))}")

# --- Example 3.4: readlines() — all lines into a list ---
print("\n--- Example 3.4: readlines() — all lines as a list ---")

with open(sample_file, 'r') as f:
    lines = f.readlines()
    print("Type:", type(lines))
    print("Number of lines:", len(lines))
    for i, line in enumerate(lines):
        print(f"  lines[{i}] = {line!r}")
    # Note: each line includes \n — use strip() to remove it!

# --- Example 3.5: Iterating line by line (BEST for large files) ---
print("\n--- Example 3.5: Iterating line by line (memory efficient!) ---")

# This is the BEST way to read files line by line.
# It doesn't load the entire file into memory — just one line at a time.
# Perfect for files that are gigabytes in size!

with open(sample_file, 'r') as f:
    for line_number, line in enumerate(f, start=1):
        clean_line = line.strip()  # Remove \n and whitespace
        print(f"  Line {line_number}: {clean_line}")

# Think of it like reading a book page by page instead of
# photocopying the entire book first.

# --- Example 3.6: Reading a CSV-like file manually ---
print("\n--- Example 3.6: Reading a CSV-like file manually ---")

csv_like_file = os.path.join(TEMP_DIR, "students.txt")
with open(csv_like_file, 'w') as f:
    f.write("Name,Age,Grade\n")
    f.write("Alice,20,A\n")
    f.write("Bob,22,B+\n")
    f.write("Charlie,19,A-\n")

with open(csv_like_file, 'r') as f:
    header = f.readline().strip().split(',')
    print(f"  Headers: {header}")
    for line in f:
        values = line.strip().split(',')
        student = dict(zip(header, values))
        print(f"  Student: {student}")

# --- Example 3.7: Reading a config-like file ---
print("\n--- Example 3.7: Reading a config-like file ---")

config_file = os.path.join(TEMP_DIR, "app.config")
with open(config_file, 'w') as f:
    f.write("# Application Configuration\n")
    f.write("app_name=MyApp\n")
    f.write("version=2.1\n")
    f.write("# Debug mode\n")
    f.write("debug=true\n")
    f.write("max_users=100\n")

config = {}
with open(config_file, 'r') as f:
    for line in f:
        line = line.strip()
        if line and not line.startswith('#'):
            key, value = line.split('=', 1)
            config[key] = value

print(f"  Parsed config: {config}")
print()


# =============================================================================
# SECTION 4: WRITING FILES
# =============================================================================
print("=" * 70)
print("SECTION 4: WRITING FILES")
print("=" * 70)

# --- Example 4.1: write() basics ---
print("\n--- Example 4.1: write() basics ---")

output_file = os.path.join(TEMP_DIR, "write_demo.txt")
with open(output_file, 'w') as f:
    # write() does NOT add a newline automatically!
    f.write("First line")
    f.write("Still first line!")  # These are on the SAME line
    f.write("\n")  # Now we manually add a newline
    f.write("Second line\n")
    f.write("Third line\n")

with open(output_file, 'r') as f:
    print(f.read())

# --- Example 4.2: writelines() — write a list of strings ---
print("--- Example 4.2: writelines() ---")

lines_to_write = [
    "Apple\n",
    "Banana\n",
    "Cherry\n",
    "Date\n",
]
fruits_file = os.path.join(TEMP_DIR, "fruits.txt")
with open(fruits_file, 'w') as f:
    f.writelines(lines_to_write)
    # Note: writelines() does NOT add newlines — you must include them!

with open(fruits_file, 'r') as f:
    print(f.read())

# --- Example 4.3: 'w' mode OVERWRITES! ---
print("--- Example 4.3: 'w' mode OVERWRITES — be careful! ---")

danger_file = os.path.join(TEMP_DIR, "danger.txt")

# Write some important data
with open(danger_file, 'w') as f:
    f.write("Very important data!\n")
    f.write("Do not delete!\n")

# Oops! Opening with 'w' again DESTROYS the old content
with open(danger_file, 'w') as f:
    f.write("Oops, old data is gone!\n")

with open(danger_file, 'r') as f:
    print("After second 'w' open:")
    print(f.read())

# --- Example 4.4: 'a' mode APPENDS safely ---
print("--- Example 4.4: 'a' mode appends to end ---")

log_file = os.path.join(TEMP_DIR, "app.log")
# Simulate multiple log entries
for i in range(1, 4):
    with open(log_file, 'a') as f:
        f.write(f"[LOG {i}] Something happened\n")

with open(log_file, 'r') as f:
    print("Log file contents:")
    print(f.read())

# --- Example 4.5: Using print() to write to a file ---
print("--- Example 4.5: print() with file parameter ---")

report_file = os.path.join(TEMP_DIR, "report.txt")
with open(report_file, 'w') as f:
    # print() automatically adds \n and can format nicely!
    print("=== Sales Report ===", file=f)
    print(f"Total Sales: ${12345.67:.2f}", file=f)
    print(f"Items Sold: {42}", file=f)
    print("=" * 20, file=f)

with open(report_file, 'r') as f:
    print(f.read())

# --- Example 4.6: Building a simple log system ---
print("--- Example 4.6: Simple logging system ---")

import datetime  # noqa: E402


def log_message(filepath, level, message):
    """Append a timestamped log message to a file."""
    timestamp = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    with open(filepath, 'a') as f:
        f.write(f"[{timestamp}] [{level}] {message}\n")


detailed_log = os.path.join(TEMP_DIR, "detailed.log")
log_message(detailed_log, "INFO", "Application started")
log_message(detailed_log, "WARNING", "Disk space low")
log_message(detailed_log, "ERROR", "Connection timeout")

with open(detailed_log, 'r') as f:
    print(f.read())

# --- Example 4.7: Writing numbers and other types ---
print("--- Example 4.7: Writing non-string data ---")

data_file = os.path.join(TEMP_DIR, "numbers.txt")
numbers = [10, 20, 30, 40, 50]

with open(data_file, 'w') as f:
    for num in numbers:
        # write() only accepts strings, so convert!
        f.write(str(num) + "\n")

# Reading them back as integers
with open(data_file, 'r') as f:
    loaded_numbers = [int(line.strip()) for line in f]
    print(f"Loaded numbers: {loaded_numbers}")
    print(f"Sum: {sum(loaded_numbers)}")

print()


# =============================================================================
# SECTION 5: WORKING WITH PATHS
# =============================================================================
print("=" * 70)
print("SECTION 5: WORKING WITH PATHS")
print("=" * 70)

# Think of file paths like addresses:
#   - The directory is the street
#   - The filename is the house number
#   - os.path.join() is like a GPS that formats the address correctly
#     for whatever country (operating system) you're in

# --- Example 5.1: os.path.join() — cross-platform paths ---
print("\n--- Example 5.1: os.path.join() ---")

# NEVER manually concatenate paths with "/" or "\\"!
# Different operating systems use different separators.
# os.path.join() handles this automatically.

path = os.path.join("home", "user", "documents", "file.txt")
print(f"  Joined path: {path}")

nested_path = os.path.join(TEMP_DIR, "subdir", "data", "file.txt")
print(f"  Nested path: {nested_path}")

# --- Example 5.2: Checking if paths exist ---
print("\n--- Example 5.2: Path existence checks ---")

print(f"  Does TEMP_DIR exist?     {os.path.exists(TEMP_DIR)}")
print(f"  Is TEMP_DIR a directory? {os.path.isdir(TEMP_DIR)}")
print(f"  Is TEMP_DIR a file?      {os.path.isfile(TEMP_DIR)}")

test_file_path = os.path.join(TEMP_DIR, "sample_read.txt")
print(f"  Does sample_read.txt exist? {os.path.exists(test_file_path)}")
print(f"  Is it a file?               {os.path.isfile(test_file_path)}")

fake_path = os.path.join(TEMP_DIR, "nonexistent.txt")
print(f"  Does nonexistent.txt exist? {os.path.exists(fake_path)}")

# --- Example 5.3: Creating directories ---
print("\n--- Example 5.3: Creating directories with os.makedirs() ---")

new_dir = os.path.join(TEMP_DIR, "level1", "level2", "level3")
os.makedirs(new_dir, exist_ok=True)  # exist_ok=True prevents error
print(f"  Created nested directories: {new_dir}")
print(f"  Does it exist? {os.path.isdir(new_dir)}")

# Create a file inside the nested directory
deep_file = os.path.join(new_dir, "deep_file.txt")
with open(deep_file, 'w') as f:
    f.write("I'm deep in the directory tree!\n")
print(f"  Created file: {deep_file}")

# --- Example 5.4: Listing directory contents ---
print("\n--- Example 5.4: os.listdir() ---")

print("  Files in TEMP_DIR:")
for item in sorted(os.listdir(TEMP_DIR)):
    full_path = os.path.join(TEMP_DIR, item)
    item_type = "DIR " if os.path.isdir(full_path) else "FILE"
    print(f"    [{item_type}] {item}")

# --- Example 5.5: pathlib.Path — the MODERN way ---
print("\n--- Example 5.5: pathlib.Path (modern approach) ---")

# pathlib provides an object-oriented interface to paths.
# It's cleaner and more intuitive than os.path.

p = Path(TEMP_DIR)
print(f"  Path object: {p}")
print(f"  Name:        {p.name}")
print(f"  Parent:      {p.parent}")
print(f"  Exists:      {p.exists()}")
print(f"  Is dir:      {p.is_dir()}")

# Creating paths with / operator (much cleaner!)
new_path = p / "pathlib_demo" / "subdir"
new_path.mkdir(parents=True, exist_ok=True)
print(f"  Created: {new_path}")

# Writing and reading with pathlib
pathlib_file = new_path / "hello.txt"
pathlib_file.write_text("Hello from pathlib!\nThis is so clean.\n")
content = pathlib_file.read_text()
print(f"  File content: {content.strip()}")

# --- Example 5.6: Path.glob() for pattern matching ---
print("\n--- Example 5.6: Path.glob() ---")

# Create some test files
for ext in ['txt', 'txt', 'csv', 'json', 'txt']:
    name = f"test_{ext}_file.{ext}"
    fpath = Path(TEMP_DIR) / name
    fpath.write_text(f"I am a .{ext} file\n")

print("  All .txt files:")
for txt_file in Path(TEMP_DIR).glob("*.txt"):
    print(f"    {txt_file.name}")

print("  All files (recursive) with ** pattern:")
for any_file in Path(TEMP_DIR).glob("**/*.*"):
    if any_file.is_file():
        print(f"    {any_file.relative_to(TEMP_DIR)}")

# --- Example 5.7: Useful path operations ---
print("\n--- Example 5.7: Path decomposition ---")

example_path = Path("/home/user/documents/report_2024.txt")
print(f"  Full path:  {example_path}")
print(f"  Name:       {example_path.name}")       # report_2024.txt
print(f"  Stem:       {example_path.stem}")       # report_2024
print(f"  Suffix:     {example_path.suffix}")     # .txt
print(f"  Parent:     {example_path.parent}")     # /home/user/documents
print(f"  Parts:      {example_path.parts}")

print()


# =============================================================================
# SECTION 6: WORKING WITH CSV
# =============================================================================
print("=" * 70)
print("SECTION 6: WORKING WITH CSV")
print("=" * 70)

# CSV = Comma-Separated Values
# Think of it as a simple spreadsheet stored as text.
# Each line is a row, values are separated by commas.
#
# Why use the csv module instead of split(',')?
# Because real CSV data can have commas INSIDE quotes:
#   "Smith, John",25,New York
# The csv module handles this correctly!

# --- Example 6.1: Writing CSV with csv.writer ---
print("\n--- Example 6.1: csv.writer ---")

csv_file = os.path.join(TEMP_DIR, "students.csv")
students = [
    ["Name", "Age", "Grade", "City"],
    ["Alice", 20, "A", "Istanbul"],
    ["Bob", 22, "B+", "Ankara"],
    ["Charlie", 19, "A-", "Izmir"],
    ["Diana", 21, "A", "Bursa"],
]

with open(csv_file, 'w', newline='') as f:
    writer = csv.writer(f)
    for row in students:
        writer.writerow(row)
    # Or write all at once:
    # writer.writerows(students)

print(f"  Wrote {len(students)} rows to {csv_file}")

# --- Example 6.2: Reading CSV with csv.reader ---
print("\n--- Example 6.2: csv.reader ---")

with open(csv_file, 'r', newline='') as f:
    reader = csv.reader(f)
    header = next(reader)  # First row is the header
    print(f"  Header: {header}")
    for row in reader:
        print(f"  Row: {row}")

# --- Example 6.3: csv.DictWriter — write dicts as rows ---
print("\n--- Example 6.3: csv.DictWriter ---")

dict_csv = os.path.join(TEMP_DIR, "products.csv")
products = [
    {"name": "Laptop", "price": 999.99, "stock": 50},
    {"name": "Mouse", "price": 29.99, "stock": 200},
    {"name": "Keyboard", "price": 79.99, "stock": 150},
]

fieldnames = ["name", "price", "stock"]
with open(dict_csv, 'w', newline='') as f:
    writer = csv.DictWriter(f, fieldnames=fieldnames)
    writer.writeheader()  # Writes the header row
    writer.writerows(products)

print(f"  Wrote {len(products)} products")

# --- Example 6.4: csv.DictReader — read rows as dicts ---
print("\n--- Example 6.4: csv.DictReader ---")

with open(dict_csv, 'r', newline='') as f:
    reader = csv.DictReader(f)
    print(f"  Fields: {reader.fieldnames}")
    for row in reader:
        # DictReader gives you OrderedDict / dict for each row
        print(f"  {row['name']:10s} ${float(row['price']):8.2f}"
              f"  (stock: {row['stock']})")

# --- Example 6.5: Practical — calculating grade statistics ---
print("\n--- Example 6.5: Grade statistics from CSV ---")

grades_csv = os.path.join(TEMP_DIR, "grades.csv")
with open(grades_csv, 'w', newline='') as f:
    writer = csv.writer(f)
    writer.writerow(["Student", "Math", "Science", "English"])
    writer.writerow(["Alice", 92, 88, 95])
    writer.writerow(["Bob", 78, 85, 72])
    writer.writerow(["Charlie", 95, 91, 89])
    writer.writerow(["Diana", 88, 94, 91])

with open(grades_csv, 'r', newline='') as f:
    reader = csv.DictReader(f)
    print(f"  {'Student':10s} {'Math':>6s} {'Sci':>6s} {'Eng':>6s}"
          f" {'Avg':>6s}")
    print(f"  {'-' * 40}")
    for row in reader:
        math = int(row['Math'])
        science = int(row['Science'])
        english = int(row['English'])
        average = (math + science + english) / 3
        print(f"  {row['Student']:10s} {math:6d} {science:6d}"
              f" {english:6d} {average:6.1f}")

print()


# =============================================================================
# SECTION 7: WORKING WITH JSON
# =============================================================================
print("=" * 70)
print("SECTION 7: WORKING WITH JSON")
print("=" * 70)

# JSON = JavaScript Object Notation
# Think of JSON as a universal language for data.
# Almost every programming language can read/write JSON.
# It looks very similar to Python dictionaries and lists!
#
# Python  <-->  JSON
# dict    <-->  object {}
# list    <-->  array []
# str     <-->  string ""
# int     <-->  number
# float   <-->  number
# True    <-->  true
# False   <-->  false
# None    <-->  null

# --- Example 7.1: json.dumps() — Python to JSON string ---
print("\n--- Example 7.1: json.dumps() (Python -> JSON string) ---")

person = {
    "name": "Alice",
    "age": 25,
    "hobbies": ["reading", "coding", "hiking"],
    "address": {
        "city": "Istanbul",
        "country": "Turkey"
    },
    "is_student": True,
    "gpa": None
}

# Convert to JSON string
json_string = json.dumps(person)
print(f"  Compact: {json_string}")

# Pretty-printed (indent=2 makes it human-readable)
pretty_json = json.dumps(person, indent=2)
print(f"  Pretty:\n{pretty_json}")

# With Turkish characters — ensure_ascii=False preserves them
turkish_data = {"sehir": "Istanbul", "ulke": "Turkiye"}
print(f"  ASCII:    {json.dumps(turkish_data)}")
print(f"  Unicode:  {json.dumps(turkish_data, ensure_ascii=False)}")

# --- Example 7.2: json.loads() — JSON string to Python ---
print("\n--- Example 7.2: json.loads() (JSON string -> Python) ---")

json_text = '{"name": "Bob", "scores": [85, 92, 78], "active": true}'
data = json.loads(json_text)
print(f"  Type: {type(data)}")
print(f"  Name: {data['name']}")
print(f"  Scores: {data['scores']}")
print(f"  Active: {data['active']} (type: {type(data['active'])})")

# --- Example 7.3: json.dump() — write directly to file ---
print("\n--- Example 7.3: json.dump() (write to file) ---")

settings = {
    "theme": "dark",
    "font_size": 14,
    "auto_save": True,
    "recent_files": [
        "project.py",
        "data.csv",
        "notes.txt"
    ],
    "window": {
        "width": 1200,
        "height": 800
    }
}

settings_file = os.path.join(TEMP_DIR, "settings.json")
with open(settings_file, 'w') as f:
    json.dump(settings, f, indent=2)

print(f"  Saved settings to {settings_file}")

# --- Example 7.4: json.load() — read directly from file ---
print("\n--- Example 7.4: json.load() (read from file) ---")

with open(settings_file, 'r') as f:
    loaded_settings = json.load(f)

print(f"  Theme: {loaded_settings['theme']}")
print(f"  Font size: {loaded_settings['font_size']}")
print(f"  Window: {loaded_settings['window']}")
print(f"  Recent files: {loaded_settings['recent_files']}")

# --- Example 7.5: Practical — Todo list with JSON ---
print("\n--- Example 7.5: Todo list with JSON ---")

todo_file = os.path.join(TEMP_DIR, "todos.json")


def save_todos(filepath, todos):
    """Save todo list to a JSON file."""
    with open(filepath, 'w') as f:
        json.dump(todos, f, indent=2)


def load_todos(filepath):
    """Load todo list from a JSON file."""
    if os.path.exists(filepath):
        with open(filepath, 'r') as f:
            return json.load(f)
    return []


def add_todo(filepath, task):
    """Add a new todo item."""
    todos = load_todos(filepath)
    todos.append({
        "task": task,
        "done": False,
        "id": len(todos) + 1
    })
    save_todos(filepath, todos)
    return todos


def complete_todo(filepath, task_id):
    """Mark a todo as completed."""
    todos = load_todos(filepath)
    for todo in todos:
        if todo["id"] == task_id:
            todo["done"] = True
            break
    save_todos(filepath, todos)
    return todos


# Use the todo system
add_todo(todo_file, "Learn Python file handling")
add_todo(todo_file, "Practice JSON operations")
add_todo(todo_file, "Build a project")
complete_todo(todo_file, 1)

todos = load_todos(todo_file)
for todo in todos:
    status = "[x]" if todo["done"] else "[ ]"
    print(f"  {status} {todo['id']}. {todo['task']}")

# --- Example 7.6: Handling nested JSON data ---
print("\n--- Example 7.6: Complex nested JSON ---")

school_data = {
    "school": "Python Academy",
    "year": 2026,
    "classes": [
        {
            "name": "Beginner Python",
            "teacher": "Dr. Smith",
            "students": [
                {"name": "Alice", "grade": 92},
                {"name": "Bob", "grade": 85}
            ]
        },
        {
            "name": "Advanced Python",
            "teacher": "Prof. Jones",
            "students": [
                {"name": "Charlie", "grade": 95},
                {"name": "Diana", "grade": 98}
            ]
        }
    ]
}

school_file = os.path.join(TEMP_DIR, "school.json")
with open(school_file, 'w') as f:
    json.dump(school_data, f, indent=2)

with open(school_file, 'r') as f:
    loaded = json.load(f)

for cls in loaded["classes"]:
    print(f"  Class: {cls['name']} (Teacher: {cls['teacher']})")
    for student in cls["students"]:
        print(f"    - {student['name']}: {student['grade']}")

print()


# =============================================================================
# SECTION 8: EXCEPTION HANDLING DURING I/O
# =============================================================================
print("=" * 70)
print("SECTION 8: EXCEPTION HANDLING DURING I/O")
print("=" * 70)

# File operations are RISKY. Many things can go wrong:
# - File doesn't exist
# - No permission to read/write
# - Disk is full
# - Path is a directory, not a file
# - Encoding issues (special characters)
#
# Think of it like driving: you wear a seatbelt not because you PLAN
# to crash, but because you MIGHT. Exception handling is your seatbelt.

# --- Example 8.1: FileNotFoundError ---
print("\n--- Example 8.1: FileNotFoundError ---")

try:
    with open("/nonexistent/path/file.txt", 'r') as f:
        content = f.read()
except FileNotFoundError as e:
    print(f"  Caught FileNotFoundError: {e}")

# --- Example 8.2: PermissionError ---
print("\n--- Example 8.2: PermissionError ---")

# On most systems, writing to root-level paths requires permission
try:
    with open("/root_test_file_no_permission.txt", 'w') as f:
        f.write("test")
except PermissionError as e:
    print(f"  Caught PermissionError: {e}")
except OSError as e:
    print(f"  Caught OSError: {e}")

# --- Example 8.3: IsADirectoryError ---
print("\n--- Example 8.3: IsADirectoryError ---")

try:
    with open(TEMP_DIR, 'r') as f:  # TEMP_DIR is a directory!
        content = f.read()
except IsADirectoryError as e:
    print(f"  Caught IsADirectoryError: {e}")

# --- Example 8.4: Handling encoding issues ---
print("\n--- Example 8.4: Encoding ---")

# Always specify encoding='utf-8' for consistent behavior across
# platforms. Without it, Python uses the system's default encoding,
# which varies (Windows often uses 'cp1252').

encoded_file = os.path.join(TEMP_DIR, "encoded.txt")
with open(encoded_file, 'w', encoding='utf-8') as f:
    f.write("Hello in Turkish: Merhaba!\n")
    f.write("Special chars: cafe\n")

with open(encoded_file, 'r', encoding='utf-8') as f:
    print(f"  Content: {f.read().strip()}")

# --- Example 8.5: Robust file reading function ---
print("\n--- Example 8.5: Robust file reading function ---")


def safe_read_file(filepath, default=""):
    """
    Safely read a file with comprehensive error handling.

    Args:
        filepath: Path to the file to read.
        default: Value to return if reading fails.

    Returns:
        File contents as string, or default value on error.
    """
    try:
        with open(filepath, 'r', encoding='utf-8') as f:
            return f.read()
    except FileNotFoundError:
        print(f"  [WARN] File not found: {filepath}")
        return default
    except PermissionError:
        print(f"  [WARN] No permission: {filepath}")
        return default
    except IsADirectoryError:
        print(f"  [WARN] Path is a directory: {filepath}")
        return default
    except UnicodeDecodeError:
        print(f"  [WARN] Encoding error: {filepath}")
        return default
    except OSError as e:
        print(f"  [WARN] OS error: {e}")
        return default


# Test the robust function
result1 = safe_read_file(os.path.join(TEMP_DIR, "sample_read.txt"))
print(f"  Valid file (first 40 chars): {result1[:40]}...")

result2 = safe_read_file("/nonexistent/file.txt")
print(f"  Missing file returned: '{result2}'")

result3 = safe_read_file(TEMP_DIR)
print(f"  Directory returned: '{result3}'")

# --- Example 8.6: Safe file writing with backup ---
print("\n--- Example 8.6: Safe write with backup ---")


def safe_write_file(filepath, content):
    """Write to file with backup — if writing fails, old data survives."""
    backup_path = filepath + ".bak"
    try:
        # Backup existing file
        if os.path.exists(filepath):
            shutil.copy2(filepath, backup_path)

        with open(filepath, 'w', encoding='utf-8') as f:
            f.write(content)
        print(f"  Successfully wrote to {os.path.basename(filepath)}")

        # Remove backup on success
        if os.path.exists(backup_path):
            os.remove(backup_path)

    except OSError as e:
        print(f"  [ERROR] Write failed: {e}")
        # Restore from backup
        if os.path.exists(backup_path):
            shutil.move(backup_path, filepath)
            print("  [INFO] Restored from backup")


test_path = os.path.join(TEMP_DIR, "safe_write.txt")
safe_write_file(test_path, "Important data version 1\n")
safe_write_file(test_path, "Important data version 2\n")

print()


# =============================================================================
# EXERCISES
# =============================================================================
print("=" * 70)
print("EXERCISES")
print("=" * 70)

print("""
EXERCISE 1: Line Counter
    Write a function count_lines(filepath) that takes a file path and
    returns the number of non-empty lines in the file.
    Test it by creating a file with some blank lines mixed in.

    Hint: Use strip() to check if a line is empty.

EXERCISE 2: Word Frequency Counter
    Write a function word_frequency(filepath) that reads a text file
    and returns a dictionary of {word: count} for every word in the file.
    Words should be lowercased. Test with a small text file.

    Hint: Use split() to break lines into words, lower() to normalize.

EXERCISE 3: CSV Report Generator
    Create a CSV file with columns: Product, Price, Quantity.
    Write a function that reads this CSV and produces a report showing
    each product's total value (Price * Quantity) and the grand total.

    Hint: Use csv.DictReader and convert strings to float/int.

EXERCISE 4: JSON Contact Book
    Build a simple contact book using JSON:
    - add_contact(name, phone, email) -> saves to contacts.json
    - find_contact(name) -> returns contact info or None
    - list_contacts() -> prints all contacts

    Hint: Load existing data, modify it, save it back.

EXERCISE 5: File Backup Tool
    Write a function backup_file(filepath) that:
    1. Checks if the file exists
    2. Creates a backup with a timestamp in the name
       (e.g., "data.txt" -> "data_20260319_143022.txt")
    3. Returns the backup file path
    Handle all possible errors gracefully.

    Hint: Use datetime.datetime.now().strftime() for the timestamp,
    and Path for easy filename manipulation.
""")


# =============================================================================
# CLEANUP
# =============================================================================
print("=" * 70)
print("CLEANUP")
print("=" * 70)
print(f"\nCleaning up temporary directory: {TEMP_DIR}")
shutil.rmtree(TEMP_DIR)
print("Done! All temporary files removed.")
print()
print("Lesson 15 complete! You now know how to:")
print("  - Open, read, write, and close files safely")
print("  - Use the 'with' statement (always!)")
print("  - Work with file paths using os.path and pathlib")
print("  - Read and write CSV files")
print("  - Read and write JSON files")
print("  - Handle file I/O errors gracefully")
