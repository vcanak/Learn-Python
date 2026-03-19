# ============================================================================
#                    MULTIDIMENSIONAL DATA TYPES
# ============================================================================
# Multidimensional data structures are collections that contain other
# collections. They let us represent complex, structured data like:
#   - Tables / grids / matrices (2D lists)
#   - Nested records (list of dicts, dict of lists)
#   - Trees and hierarchies (nested dicts)
#
# In Python, we build these by nesting lists, dicts, and tuples.
#
# WHY DOES THIS MATTER?
# ---------------------
# Almost every real-world program deals with structured data:
#   - A spreadsheet is a 2D grid (rows and columns).
#   - A database table is a list of records (list of dicts).
#   - A JSON response from a web API is usually nested dicts/lists.
#   - A game board (chess, tic-tac-toe) is a 2D list.
#   - Image pixels are stored as 2D or 3D arrays.
#
# If you only know flat lists, you can only represent flat data.
# Multidimensional structures let you model the REAL shape of your data.
#
# REAL-WORLD ANALOGY:
# Think of a filing cabinet:
#   - A flat list is a single drawer with papers in a row.
#   - A 2D list is a cabinet with multiple drawers, each holding papers.
#   - A nested dict is a cabinet where each drawer has labeled folders
#     and each folder has labeled documents inside.
# ============================================================================

# We use defaultdict later in this file, so we import it at the top.
# RULE: Python style (PEP 8) says imports should always go at the top of
# the file, not scattered in the middle of your code.
from collections import defaultdict


# ════════════════════════════════════════════════════════════════════════════
#                          1. 2D LISTS (MATRICES)
# ════════════════════════════════════════════════════════════════════════════
# A 2D list is a list of lists, where each inner list is a "row".
#
# REAL-WORLD ANALOGY:
# Think of a spreadsheet (like Excel or Google Sheets):
#   - The outer list = the whole spreadsheet
#   - Each inner list = one row in the spreadsheet
#   - Each element inside an inner list = one cell
#
# Visual layout:
#   matrix = [
#       [row0_col0, row0_col1, row0_col2],   # Row 0
#       [row1_col0, row1_col1, row1_col2],   # Row 1
#       [row2_col0, row2_col1, row2_col2],   # Row 2
#   ]
#
# Access: matrix[row][col]
#   - First index  → which row (which inner list)
#   - Second index → which column (which element in that inner list)
#
# WHY TWO BRACKETS?
# matrix[1] gives you the ENTIRE row 1 (which is itself a list).
# matrix[1][2] says: "go to row 1, THEN go to column 2 in that row."
# It's like giving directions: "Go to floor 1, then room 2."

print("=" * 60)
print("              1. 2D LISTS (MATRICES)")
print("=" * 60)

# --- Example 1.1: Creating a 2D list ---
matrix = [
    [1, 2, 3],
    [4, 5, 6],
    [7, 8, 9]
]

print("Matrix:")
for row in matrix:
    print(row)

# Accessing elements
# Think of it as: matrix[row_number][column_number]
# Row and column numbers start at 0 (zero-based indexing).
print(f"\nmatrix[0][0] = {matrix[0][0]}")   # 1  (top-left)
print(f"matrix[1][2] = {matrix[1][2]}")     # 6  (row 1, col 2)
print(f"matrix[2][1] = {matrix[2][1]}")     # 8  (row 2, col 1)

# You can also access an entire row:
print(f"\nEntire row 0: {matrix[0]}")         # [1, 2, 3]
print(f"Entire row 2: {matrix[2]}")           # [7, 8, 9]

# To get an entire COLUMN, you need a loop or list comprehension,
# because columns aren't stored as separate lists:
col_0 = [row[0] for row in matrix]
print(f"Entire col 0: {col_0}")               # [1, 4, 7]


# --- Example 1.2: Iterating with indices ---
# Sometimes you need to know WHERE you are (row index, col index).
# range(len(matrix)) gives you 0, 1, 2 for a 3-row matrix.
print("\nIterating with indices:")
for i in range(len(matrix)):           # i = row index
    for j in range(len(matrix[i])):    # j = col index
        print(f"  matrix[{i}][{j}] = {matrix[i][j]}")


# --- Example 1.3: Iterating with enumerate ---
# enumerate() is the Pythonic way to get both the index AND the value.
# It's cleaner than range(len(...)).
# enumerate(matrix) yields: (0, [1,2,3]), (1, [4,5,6]), (2, [7,8,9])
print("\nPretty print with enumerate:")
for i, row in enumerate(matrix):
    for j, val in enumerate(row):
        # :3 means "pad to 3 characters wide" for alignment
        print(f"{val:3}", end="")
    print()  # newline after each row


# --- Example 1.4: Creating a matrix dynamically ---
# What if you don't know the size in advance? Use list comprehension.
# This creates a 3x4 matrix filled with zeros.
rows, cols = 3, 4
zero_matrix = [[0 for _ in range(cols)] for _ in range(rows)]
# Reading this inside-out:
#   [0 for _ in range(cols)]  → creates one row of zeros: [0, 0, 0, 0]
#   [... for _ in range(rows)] → repeats that 3 times to make 3 rows
#
# The underscore _ is a convention meaning "I don't need this variable."
# We just want to repeat something, we don't care about the loop counter.
print(f"\nZero matrix ({rows}x{cols}):")
for row in zero_matrix:
    print(row)

# COMMON MISTAKE: Don't use [[0]*cols]*rows — all rows share the same list!
# bad_matrix = [[0]*4]*3
# bad_matrix[0][0] = 99  # This changes ALL rows, not just row 0!
# Why? Because * on a list creates references (pointers) to the SAME
# inner list, not independent copies. It's like giving 3 people the
# same sheet of paper — if one person writes on it, everyone sees it.
#
# SAFE alternative with *:
#   safe_matrix = [[0]*cols for _ in range(rows)]
# This is fine because each iteration of the comprehension creates a
# NEW list with [0]*cols.

# Let's demonstrate the mistake vs the fix:
print("\n--- Demonstrating the [[0]*cols]*rows mistake ---")
bad_matrix = [[0] * 4] * 3
bad_matrix[0][0] = 99
print("bad_matrix after setting [0][0]=99:")
for row in bad_matrix:
    print(f"  {row}")  # ALL rows show 99!

safe_matrix = [[0] * 4 for _ in range(3)]
safe_matrix[0][0] = 99
print("safe_matrix after setting [0][0]=99:")
for row in safe_matrix:
    print(f"  {row}")  # Only row 0 shows 99


# --- Example 1.5: Modifying elements in a 2D list ---
# Since lists are mutable, you can change individual cells:
print("\n--- Modifying elements ---")
grid = [[0] * 3 for _ in range(3)]
grid[0][0] = 1   # top-left
grid[1][1] = 1   # center
grid[2][2] = 1   # bottom-right
print("Identity-like grid:")
for row in grid:
    print(row)


# --- Example 1.6: Matrix operations ---
print("\n--- Matrix Operations ---")

# Transpose: swap rows and columns
# Row i, Column j becomes Row j, Column i
#   Original:    Transposed:
#   1 2 3        1 4 7
#   4 5 6   ->   2 5 8
#   7 8 9        3 6 9
#
# WHY? Transposing is common in data science (switch features/samples),
# image processing (rotate), and linear algebra.

transposed = [
    [matrix[j][i] for j in range(len(matrix))]
    for i in range(len(matrix[0]))
]
print("Transposed:")
for row in transposed:
    print(row)

# ALTERNATIVE: Using zip() — a more Pythonic way to transpose
# zip(*matrix) "unzips" the rows, effectively transposing.
transposed_zip = [list(row) for row in zip(*matrix)]
print("Transposed (using zip):")
for row in transposed_zip:
    print(row)

# Sum of all elements
# This is a NESTED comprehension: for each row, for each val in row.
total = sum(val for row in matrix for val in row)
print(f"\nSum of all elements: {total}")

# Sum of each row
row_sums = [sum(row) for row in matrix]
print(f"Row sums: {row_sums}")

# Sum of each column
col_sums = [
    sum(matrix[r][c] for r in range(len(matrix)))
    for c in range(len(matrix[0]))
]
print(f"Column sums: {col_sums}")

# Diagonal elements (main diagonal)
# The main diagonal is where row index == column index.
diagonal = [matrix[i][i] for i in range(len(matrix))]
print(f"Main diagonal: {diagonal}")

# Anti-diagonal (top-right to bottom-left)
# For a 3x3 matrix, these are positions (0,2), (1,1), (2,0).
n = len(matrix)
anti_diagonal = [matrix[i][n - 1 - i] for i in range(n)]
print(f"Anti-diagonal: {anti_diagonal}")

# --- Example 1.7: Searching in a 2D list ---
print("\n--- Searching in a 2D list ---")
# Find the position of a value
target = 5
found = False
for i, row in enumerate(matrix):
    for j, val in enumerate(row):
        if val == target:
            print(f"Found {target} at position [{i}][{j}]")
            found = True
            break
    if found:
        break

# ALTERNATIVE: Find ALL positions of a value
positions = [
    (i, j)
    for i, row in enumerate(matrix)
    for j, val in enumerate(row)
    if val == target
]
print(f"All positions of {target}: {positions}")


# ════════════════════════════════════════════════════════════════════════════
#                    2. LIST OF DICTIONARIES
# ════════════════════════════════════════════════════════════════════════════
# Very common pattern: each dict is a "record", the list is a "table".
# Think of it like rows in a spreadsheet or database.
#
# REAL-WORLD ANALOGY:
# Imagine a class roster on paper:
#   Name       | Age | Grade | City
#   -----------+-----+-------+---------
#   Alice      |  21 |    90 | Istanbul
#   Bob        |  22 |    75 | Ankara
#
# Each ROW is a dictionary (one student's data).
# The whole TABLE is a list of those dictionaries.
#
# WHY DOES THIS MATTER?
# This is THE most common way to handle structured data in Python.
# Web APIs return data in this format (JSON). Databases return rows
# like this. Pandas DataFrames are built on this concept. If you
# learn this pattern well, you'll use it in almost every project.

print("\n" + "=" * 60)
print("            2. LIST OF DICTIONARIES")
print("=" * 60)

students = [
    {"name": "Alice",   "age": 21, "grade": 90, "city": "Istanbul"},
    {"name": "Bob",     "age": 22, "grade": 75, "city": "Ankara"},
    {"name": "Charlie", "age": 20, "grade": 95, "city": "Istanbul"},
    {"name": "Diana",   "age": 23, "grade": 82, "city": "Izmir"},
    {"name": "Eve",     "age": 21, "grade": 88, "city": "Ankara"},
]

# Print all students
# s['name'] uses bracket notation to access a dict value by key.
# The f-string formatting {:10} means "pad to 10 characters wide."
print("All students:")
for s in students:
    print(
        f"  {s['name']:10} Age: {s['age']}  "
        f"Grade: {s['grade']}  City: {s['city']}"
    )

# Filter: students from Istanbul
# List comprehension with a condition (if clause).
# This reads like English: "give me s, for each s in students,
# if s's city is Istanbul."
istanbul_students = [s for s in students if s["city"] == "Istanbul"]
print(f"\nIstanbul students: "
      f"{[s['name'] for s in istanbul_students]}")

# ALTERNATIVE: Using the filter() function
# filter() takes a function and an iterable, returns matching items.
istanbul_filter = list(
    filter(lambda s: s["city"] == "Istanbul", students)
)
print(f"Istanbul (filter): "
      f"{[s['name'] for s in istanbul_filter]}")

# Sort by grade (descending)
# sorted() returns a NEW sorted list (original is unchanged).
# key=lambda s: s["grade"] tells Python "sort by this value."
# reverse=True means highest first.
sorted_students = sorted(
    students, key=lambda s: s["grade"], reverse=True
)
print(f"Top students: "
      f"{[(s['name'], s['grade']) for s in sorted_students]}")

# ALTERNATIVE: Sort by multiple criteria
# Sort by city first, then by grade (descending) within each city.
multi_sorted = sorted(
    students, key=lambda s: (s["city"], -s["grade"])
)
print("Sorted by city, then grade (desc):")
for s in multi_sorted:
    print(f"  {s['city']:10} {s['name']:10} {s['grade']}")

# Average grade
avg = sum(s["grade"] for s in students) / len(students)
print(f"\nAverage grade: {avg}")

# Group by city
# defaultdict(list) means: if a key doesn't exist yet, create it
# with an empty list as the default value. This saves you from
# checking "if key in dict" every time.
by_city = defaultdict(list)
for s in students:
    by_city[s["city"]].append(s["name"])
print(f"By city: {dict(by_city)}")

# --- Adding and removing records ---
print("\n--- Adding and removing records ---")

# Add a new student
students.append(
    {"name": "Frank", "age": 22, "grade": 79, "city": "Izmir"}
)
print(f"After adding Frank: {len(students)} students")

# Remove a student by name
students = [s for s in students if s["name"] != "Frank"]
print(f"After removing Frank: {len(students)} students")

# --- Updating records ---
# Give everyone a 5-point bonus (capped at 100)
for s in students:
    s["grade"] = min(s["grade"] + 5, 100)
print("After 5-point bonus:")
for s in students:
    print(f"  {s['name']:10} Grade: {s['grade']}")

# Reset grades for remaining examples
students = [
    {"name": "Alice",   "age": 21, "grade": 90, "city": "Istanbul"},
    {"name": "Bob",     "age": 22, "grade": 75, "city": "Ankara"},
    {"name": "Charlie", "age": 20, "grade": 95, "city": "Istanbul"},
    {"name": "Diana",   "age": 23, "grade": 82, "city": "Izmir"},
    {"name": "Eve",     "age": 21, "grade": 88, "city": "Ankara"},
]


# ════════════════════════════════════════════════════════════════════════════
#                    3. DICTIONARY OF LISTS
# ════════════════════════════════════════════════════════════════════════════
# Each key maps to a list of values. Useful for grouping related data.
#
# REAL-WORLD ANALOGY:
# Think of a teacher's grade book:
#   Math:    [85, 92, 78, 90, 88]    (scores of 5 students)
#   Science: [90, 80, 95, 70, 85]
#   English: [75, 88, 82, 95, 79]
#
# The subject name is the KEY, and the list of scores is the VALUE.
#
# WHY DOES THIS MATTER?
# This is the "column-oriented" view of data (vs "row-oriented" which
# is list-of-dicts). Each key is like a column header in a spreadsheet.
# Some operations are easier in this format, like computing the average
# of all Math scores.

print("\n" + "=" * 60)
print("            3. DICTIONARY OF LISTS")
print("=" * 60)

# Student grades by subject
grades_by_subject = {
    "Math":    [85, 92, 78, 90, 88],
    "Science": [90, 80, 95, 70, 85],
    "English": [75, 88, 82, 95, 79],
}

print("Subject averages:")
for subject, grades in grades_by_subject.items():
    avg = sum(grades) / len(grades)
    print(
        f"  {subject:10} -> avg: {avg:.1f}, "
        f"max: {max(grades)}, min: {min(grades)}"
    )

# --- Adding data to a dict of lists ---
print("\n--- Adding data ---")
# Add a new subject
grades_by_subject["History"] = [70, 65, 80, 75, 90]
print(f"Subjects now: {list(grades_by_subject.keys())}")

# Add a new score to an existing subject
grades_by_subject["Math"].append(95)
print(f"Math scores: {grades_by_subject['Math']}")

# --- Converting between list-of-dicts and dict-of-lists ---
# This is a very useful skill! Sometimes data comes in one format
# but you need it in the other.
print("\n--- Converting formats ---")

# Dict of lists -> List of dicts
# (like pivoting columns into rows)
student_names = ["Alice", "Bob", "Charlie", "Diana", "Eve"]
simple_grades = {
    "Math":    [85, 92, 78, 90, 88],
    "Science": [90, 80, 95, 70, 85],
}

list_of_dicts = []
for i, name in enumerate(student_names):
    record = {"name": name}
    for subject, scores in simple_grades.items():
        record[subject] = scores[i]
    list_of_dicts.append(record)

print("Converted to list of dicts:")
for record in list_of_dicts:
    print(f"  {record}")


# ════════════════════════════════════════════════════════════════════════════
#                     4. NESTED DICTIONARIES
# ════════════════════════════════════════════════════════════════════════════
# Dictionaries containing other dictionaries. Great for hierarchical data.
#
# REAL-WORLD ANALOGY:
# Think of a school directory:
#   School
#     -> Class A
#          -> teacher: Mr. Smith
#          -> students: 30
#          -> subjects: [Math, Science]
#     -> Class B
#          -> teacher: Ms. Johnson
#          -> students: 28
#          -> subjects: [English, History]
#
# This is a TREE structure: the school contains classes, each class
# contains its own data. JSON (used by every web API) looks exactly
# like this.
#
# WHY DOES THIS MATTER?
# Config files (JSON, YAML), API responses, and database records are
# all commonly represented as nested dictionaries. Knowing how to
# navigate and modify them is essential for web development, data
# science, and automation.

print("\n" + "=" * 60)
print("             4. NESTED DICTIONARIES")
print("=" * 60)

school = {
    "Class A": {
        "teacher": "Mr. Smith",
        "students": 30,
        "subjects": ["Math", "Science"]
    },
    "Class B": {
        "teacher": "Ms. Johnson",
        "students": 28,
        "subjects": ["English", "History"]
    }
}

# Accessing nested data
# You chain brackets: first key gets the outer dict, second key gets
# the inner dict's value.
print(f"Class A teacher: {school['Class A']['teacher']}")
print(f"Class B subjects: {school['Class B']['subjects']}")

# COMMON MISTAKE: If a key doesn't exist, you get a KeyError.
# Use .get() for safe access:
print(f"Class C teacher: "
      f"{school.get('Class C', {}).get('teacher', 'N/A')}")
# school.get('Class C', {}) returns {} if 'Class C' doesn't exist,
# then .get('teacher', 'N/A') returns 'N/A' because {} has no keys.

# Iterating
print("\nAll classes:")
for class_name, info in school.items():
    print(f"  {class_name}:")
    print(f"    Teacher:  {info['teacher']}")
    print(f"    Students: {info['students']}")
    print(f"    Subjects: {', '.join(info['subjects'])}")

# --- Modifying nested dicts ---
print("\n--- Modifying nested dicts ---")
# Add a new class
school["Class C"] = {
    "teacher": "Dr. Lee",
    "students": 25,
    "subjects": ["Art", "Music"]
}
# Modify an existing value
school["Class A"]["students"] = 31
print(f"Class A now has {school['Class A']['students']} students")
print(f"New class: {school['Class C']}")

# --- Deeply nested example: Company structure ---
print("\n--- Deeply nested example ---")
company = {
    "Engineering": {
        "Backend": {
            "lead": "Alice",
            "members": ["Bob", "Charlie"],
            "tech": ["Python", "PostgreSQL"]
        },
        "Frontend": {
            "lead": "Diana",
            "members": ["Eve"],
            "tech": ["JavaScript", "React"]
        }
    },
    "Marketing": {
        "Content": {
            "lead": "Frank",
            "members": ["Grace"],
            "tech": ["WordPress"]
        }
    }
}

# Navigate deep: company -> Engineering -> Backend -> lead
print(f"Backend lead: "
      f"{company['Engineering']['Backend']['lead']}")
# Count total members across all departments
total = 0
for dept in company.values():
    for team in dept.values():
        # +1 for the lead, plus the number of members
        total += 1 + len(team["members"])
print(f"Total employees: {total}")


# ════════════════════════════════════════════════════════════════════════════
#                     5. LIST OF TUPLES
# ════════════════════════════════════════════════════════════════════════════
# Tuples are great for fixed-structure records (like database rows).
#
# REAL-WORLD ANALOGY:
# Think of a receipt from a store:
#   Item         Price   Qty
#   Laptop       999.99   15
#   Mouse         29.99  100
#
# Each line is a tuple: (name, price, quantity).
# The entire receipt is a list of tuples.
#
# WHY TUPLES INSTEAD OF LISTS?
# - Tuples are IMMUTABLE (can't be changed after creation).
#   This is good when the data shouldn't change (e.g., a date,
#   a coordinate, a database record).
# - Tuples are slightly faster than lists.
# - Tuples can be used as dictionary keys (lists can't!).
# - Tuples signal "this is a fixed record" to other programmers.
#
# WHY TUPLES INSTEAD OF DICTS?
# - Tuples use less memory.
# - Access by index is faster than access by key.
# - But they're less readable: tuple[0] vs dict["name"].
# - Use dicts when readability matters more than performance.

print("\n" + "=" * 60)
print("              5. LIST OF TUPLES")
print("=" * 60)

# (name, price, quantity)
inventory = [
    ("Laptop",    999.99, 15),
    ("Mouse",     29.99,  100),
    ("Keyboard",  79.99,  45),
    ("Monitor",   399.99, 20),
    ("Headset",   59.99,  60),
]

# Tuple unpacking in the loop: name, price, qty = each_tuple
# This is cleaner than writing inventory[i][0], inventory[i][1], etc.
print(f"{'Product':<12} {'Price':>8} {'Qty':>5} {'Total':>10}")
print("-" * 38)
for name, price, qty in inventory:
    print(f"{name:<12} {price:>8.2f} {qty:>5} {price*qty:>10.2f}")

grand_total = sum(price * qty for _, price, qty in inventory)
print(f"{'Grand Total':<12} {'':>8} {'':>5} {grand_total:>10.2f}")

# --- Sorting a list of tuples ---
print("\n--- Sorting tuples ---")
# Sort by price (index 1)
by_price = sorted(inventory, key=lambda item: item[1])
print("Sorted by price (cheapest first):")
for name, price, qty in by_price:
    print(f"  {name:<12} ${price:.2f}")

# Sort by total value (price * qty), descending
by_value = sorted(
    inventory, key=lambda item: item[1] * item[2], reverse=True
)
print("Sorted by total value (highest first):")
for name, price, qty in by_value:
    print(f"  {name:<12} ${price * qty:,.2f}")

# --- Tuples as dictionary keys ---
# Because tuples are immutable, they can be dictionary keys.
# This is useful for things like coordinate-based lookups.
print("\n--- Tuples as dict keys ---")
city_temps = {
    ("Istanbul", "January"): 6,
    ("Istanbul", "July"): 27,
    ("Ankara", "January"): -1,
    ("Ankara", "July"): 23,
}
print(f"Istanbul in July: {city_temps[('Istanbul', 'July')]}C")
print(f"Ankara in January: {city_temps[('Ankara', 'January')]}C")


# ════════════════════════════════════════════════════════════════════════════
#                   6. 3D LISTS (ADVANCED)
# ════════════════════════════════════════════════════════════════════════════
# A 3D list is a list of 2D lists. Think of it as "layers" of matrices.
#
# REAL-WORLD ANALOGY:
# - A book: pages (layers) x lines (rows) x characters (columns)
# - A color image: height x width x 3 channels (Red, Green, Blue)
# - A Rubik's cube: 3 layers x 3 rows x 3 columns
# - Time-series data: days x hours x measurements
#
# Access pattern: cube[layer][row][col]
# You can think of it as: which floor, which row, which seat.

print("\n" + "=" * 60)
print("            6. 3D LISTS (ADVANCED)")
print("=" * 60)

# 2 layers x 3 rows x 3 cols
cube = [
    [[1, 2, 3], [4, 5, 6], [7, 8, 9]],         # layer 0
    [[10, 11, 12], [13, 14, 15], [16, 17, 18]]  # layer 1
]

# Access: cube[layer][row][col]
print(f"cube[0][1][2] = {cube[0][1][2]}")   # layer 0, row 1, col 2 -> 6
print(f"cube[1][2][0] = {cube[1][2][0]}")   # layer 1, row 2, col 0 -> 16

# Print all layers
for layer_idx, layer in enumerate(cube):
    print(f"\nLayer {layer_idx}:")
    for row in layer:
        print(f"  {row}")

# --- Creating a 3D list dynamically ---
# Create a 2x3x4 block filled with zeros
layers, rows_3d, cols_3d = 2, 3, 4
block = [
    [[0 for _ in range(cols_3d)] for _ in range(rows_3d)]
    for _ in range(layers)
]
print(f"\nEmpty 3D block ({layers}x{rows_3d}x{cols_3d}):")
for li, layer in enumerate(block):
    print(f"  Layer {li}: {layer}")

# --- Practical example: RGB pixel grid ---
# A tiny 2x2 "image" where each pixel is (R, G, B)
print("\n--- RGB Pixel Grid Example ---")
image = [
    [[255, 0, 0], [0, 255, 0]],    # row 0: red, green
    [[0, 0, 255], [255, 255, 0]],   # row 1: blue, yellow
]
color_names = {
    (255, 0, 0): "Red", (0, 255, 0): "Green",
    (0, 0, 255): "Blue", (255, 255, 0): "Yellow"
}
for r, row in enumerate(image):
    for c, pixel in enumerate(row):
        cname = color_names.get(tuple(pixel), "Unknown")
        print(f"  Pixel[{r}][{c}] = {pixel} ({cname})")


# ════════════════════════════════════════════════════════════════════════════
#                  7. CHOOSING THE RIGHT STRUCTURE
# ════════════════════════════════════════════════════════════════════════════
# A quick guide to help you decide which structure to use.

print("\n" + "=" * 60)
print("       7. CHOOSING THE RIGHT STRUCTURE")
print("=" * 60)

print("""
Use this decision guide:

  Need a grid/table of numbers?
    -> 2D list (matrix)

  Need records with named fields (like a database)?
    -> List of dicts (most readable)
    -> List of tuples (faster, less memory)
    -> List of namedtuples (best of both worlds)

  Need to group values by a key?
    -> Dict of lists

  Need hierarchical/nested data?
    -> Nested dicts

  Need a 3D structure (layers of grids)?
    -> 3D list

  Working with large numerical data?
    -> Use numpy arrays instead (external library)
""")


# ============================================================================
#                           EXERCISES
# ============================================================================

# ╔═══════════════════════════════════════════════════════════════════════════╗
# ║ EXERCISE 1 - Matrix Addition                                            ║
# ║                                                                         ║
# ║ Write a function that takes two matrices (2D lists) of the same size    ║
# ║ and returns their sum (element-wise addition).                          ║
# ║                                                                         ║
# ║ A = [[1,2],[3,4]]   B = [[5,6],[7,8]]   Result = [[6,8],[10,12]]       ║
# ╚═══════════════════════════════════════════════════════════════════════════╝

print("\n" + "=" * 60)
print("EXERCISE 1 SOLUTION - Matrix Addition")
print("=" * 60)


# Step-by-step approach (beginner-friendly):
def matrix_add(A, B):
    """Add two matrices element-wise. Both must be the same size."""
    rows = len(A)
    cols = len(A[0])
    result = []
    for i in range(rows):
        row = []
        for j in range(cols):
            row.append(A[i][j] + B[i][j])
        result.append(row)
    return result


# ALTERNATIVE: One-liner with nested list comprehension
def matrix_add_compact(A, B):
    """Same as matrix_add, but in one line."""
    return [
        [A[i][j] + B[i][j] for j in range(len(A[0]))]
        for i in range(len(A))
    ]


A = [[1, 2], [3, 4]]
B = [[5, 6], [7, 8]]
C = matrix_add(A, B)
print(f"A = {A}")
print(f"B = {B}")
print(f"A + B = {C}")
print(f"A + B (compact) = {matrix_add_compact(A, B)}")


# ╔═══════════════════════════════════════════════════════════════════════════╗
# ║ EXERCISE 2 - Flatten a Nested List                                      ║
# ║                                                                         ║
# ║ Write a function flatten(nested_list) that converts a 2D list into      ║
# ║ a 1D list.                                                              ║
# ║                                                                         ║
# ║ Input:  [[1,2,3],[4,5],[6,7,8,9]]                                      ║
# ║ Output: [1, 2, 3, 4, 5, 6, 7, 8, 9]                                   ║
# ╚═══════════════════════════════════════════════════════════════════════════╝

print("\n" + "=" * 60)
print("EXERCISE 2 SOLUTION - Flatten")
print("=" * 60)


# Approach 1: Nested list comprehension (Pythonic)
def flatten(nested_list):
    """Flatten a 2D list into a 1D list."""
    return [item for sublist in nested_list for item in sublist]
    # Read it as: "for each sublist, for each item in that sublist,
    #              collect the item."


# Approach 2: Explicit loops (beginner-friendly)
def flatten_verbose(nested_list):
    """Same as flatten, but with explicit loops."""
    result = []
    for sublist in nested_list:
        for item in sublist:
            result.append(item)
    return result


data = [[1, 2, 3], [4, 5], [6, 7, 8, 9]]
print(f"Input:  {data}")
print(f"Output: {flatten(data)}")
print(f"Output (verbose): {flatten_verbose(data)}")


# ╔═══════════════════════════════════════════════════════════════════════════╗
# ║ EXERCISE 3 - Student Report (List of Dicts)                             ║
# ║                                                                         ║
# ║ Given a list of student records (name, math, science, english),         ║
# ║ write functions to:                                                     ║
# ║ a) Add an "average" key to each student                                 ║
# ║ b) Find the top student (highest average)                               ║
# ║ c) Find the subject with the highest overall average                    ║
# ╚═══════════════════════════════════════════════════════════════════════════╝

print("\n" + "=" * 60)
print("EXERCISE 3 SOLUTION - Student Report")
print("=" * 60)

students_data = [
    {"name": "Alice",   "math": 90, "science": 85, "english": 88},
    {"name": "Bob",     "math": 72, "science": 80, "english": 75},
    {"name": "Charlie", "math": 95, "science": 92, "english": 90},
    {"name": "Diana",   "math": 65, "science": 70, "english": 80},
]

# a) Add average
# We loop through each student dict and add a new key "average".
# round(value, 1) rounds to 1 decimal place.
for s in students_data:
    s["average"] = round(
        (s["math"] + s["science"] + s["english"]) / 3, 1
    )
    print(f"  {s['name']:10} avg: {s['average']}")

# b) Top student
# max() with a key function finds the student with the highest average.
top = max(students_data, key=lambda s: s["average"])
print(f"\nTop student: {top['name']} ({top['average']})")

# c) Best subject
# For each subject, compute the average across all students.
subjects = ["math", "science", "english"]
subject_avgs = {}
for subj in subjects:
    avg = sum(s[subj] for s in students_data) / len(students_data)
    subject_avgs[subj] = round(avg, 1)
    print(f"  {subj:10} overall avg: {avg:.1f}")

best_subject = max(subject_avgs, key=subject_avgs.get)
print(f"Best subject: {best_subject} ({subject_avgs[best_subject]})")


# ╔═══════════════════════════════════════════════════════════════════════════╗
# ║ EXERCISE 4 - Tic-Tac-Toe Board                                         ║
# ║                                                                         ║
# ║ Create a 3x3 board as a 2D list. Write functions to:                    ║
# ║ a) display_board(board) - print the board nicely                        ║
# ║ b) make_move(board, row, col, player) - place X or O                    ║
# ║ c) check_winner(board) - return "X", "O", or None                      ║
# ║                                                                         ║
# ║ Simulate a short game and check for a winner.                           ║
# ╚═══════════════════════════════════════════════════════════════════════════╝

print("\n" + "=" * 60)
print("EXERCISE 4 SOLUTION - Tic-Tac-Toe")
print("=" * 60)

# This exercise is a PERFECT example of why 2D lists matter.
# A tic-tac-toe board IS a 3x3 grid. Each cell is " ", "X", or "O".


def create_board():
    """Create an empty 3x3 board filled with spaces."""
    return [[" " for _ in range(3)] for _ in range(3)]


def display_board(board):
    """Display the board in a human-friendly format."""
    for i, row in enumerate(board):
        print(" " + " | ".join(row))
        if i < 2:
            print("-----------")


def make_move(board, row, col, player):
    """
    Place a move on the board.
    Returns True if successful, False if the cell is taken.
    """
    if board[row][col] == " ":
        board[row][col] = player
        return True
    return False  # Cell already occupied!


def check_winner(board):
    """
    Check if there's a winner.
    Returns "X", "O", or None.
    """
    # Check rows and columns
    for i in range(3):
        # Check row i: all three cells in row i are the same
        if board[i][0] == board[i][1] == board[i][2] != " ":
            return board[i][0]
        # Check column i: all three cells in column i are the same
        if board[0][i] == board[1][i] == board[2][i] != " ":
            return board[0][i]
    # Check diagonals
    if board[0][0] == board[1][1] == board[2][2] != " ":
        return board[0][0]
    if board[0][2] == board[1][1] == board[2][0] != " ":
        return board[0][2]
    return None


# Simulate a game where X wins diagonally
board = create_board()
moves = [
    (0, 0, "X"),   # X in top-left
    (0, 1, "O"),   # O in top-center
    (1, 1, "X"),   # X in center
    (0, 2, "O"),   # O in top-right
    (2, 2, "X"),   # X in bottom-right -> X wins diagonal!
]
for row, col, player in moves:
    make_move(board, row, col, player)

display_board(board)
winner = check_winner(board)
print(f"\nWinner: {winner if winner else 'No winner yet'}")

# Show the winning path
if winner:
    print(f"{winner} won with a diagonal: "
          f"[0][0] -> [1][1] -> [2][2]")
