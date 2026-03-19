"""
========================================================================
  DERS 19: WORKING WITH EXTERNAL LIBRARIES
========================================================================

  In this lesson, you will learn:
    - What external libraries are and why they exist
    - How to install, manage, and organize packages with pip
    - Virtual environments and why they are essential
    - The requests library for HTTP and API calls
    - The numpy library for numerical computing
    - The pandas library for data analysis
    - A brief tour of other popular libraries

  IMPORTANT: Since external libraries may NOT be installed on your
  system, every example that uses requests, numpy, or pandas is
  wrapped in try/except ImportError. A pure-Python alternative is
  always shown so that this file runs without errors regardless
  of what you have installed.

  Real-World Analogy:
    Think of Python like a new house. It comes with some furniture
    (the standard library — os, sys, math, json, etc.). But when
    you need a dishwasher, a home theater, or a fancy espresso
    machine, you go to the hardware/electronics store. External
    libraries are that store — thousands of tools built by the
    community, ready to install and use.
========================================================================
"""

# =====================================================================
# Standard library imports (always available)
# =====================================================================
import json
import math
import os  # noqa: F401
import sys  # noqa: F401
import time
import urllib.request
import urllib.error
import urllib.parse


# =====================================================================
# SECTION 1: WHAT ARE EXTERNAL LIBRARIES?
# =====================================================================
"""
========================================================================
  SECTION 1: WHAT ARE EXTERNAL LIBRARIES?
========================================================================

  Python has two kinds of code you can import:

  1) THE STANDARD LIBRARY (built-in)
     - Comes with every Python installation
     - Examples: os, sys, math, json, datetime, re, collections
     - Always available — no installation needed

  2) THIRD-PARTY / EXTERNAL LIBRARIES
     - Written by the community (or companies)
     - Must be installed separately (usually with pip)
     - Examples: requests, numpy, pandas, flask, django

  WHY DO EXTERNAL LIBRARIES EXIST?
  ---------------------------------
  The standard library is intentionally kept small and general.
  Specialized tasks — data science, web development, machine
  learning — are better served by dedicated libraries that can
  evolve independently and faster.

  PyPI — THE PYTHON PACKAGE INDEX
  --------------------------------
  PyPI (https://pypi.org) is the official repository for
  third-party Python packages. Think of it as the "App Store"
  for Python. As of 2025, it hosts over 500,000 packages.

  When you run "pip install requests", pip goes to PyPI,
  downloads the package, and installs it.

  ANALOGY:
    Standard Library = the tools that came with your house
                       (screwdriver, hammer, pliers)
    External Library = specialty tools from the hardware store
                       (power drill, laser level, tile cutter)
    PyPI             = the hardware store itself
    pip              = your delivery service that fetches tools
========================================================================
"""

# --- Example 1: Using the standard library (always works) ---
print("=" * 60)
print("SECTION 1: Standard Library vs External Libraries")
print("=" * 60)

# Standard library — no installation needed
print("\n--- Standard library examples (always available) ---")
print(f"  math.sqrt(144)    = {math.sqrt(144)}")
print(f"  math.pi           = {math.pi}")
print(f"  os.getcwd()       = {os.getcwd()}")
print(f"  sys.version       = {sys.version.split()[0]}")
print(f"  json.dumps({{'a': 1}}) = {json.dumps({'a': 1})}")

# --- Example 2: Checking if an external library is available ---
print("\n--- Checking if external libraries are installed ---")

libraries_to_check = [
    "requests",
    "numpy",
    "pandas",
    "flask",
    "matplotlib",
]

for lib_name in libraries_to_check:
    try:
        __import__(lib_name)
        print(f"  {lib_name:15s} -> INSTALLED")
    except ImportError:
        print(f"  {lib_name:15s} -> NOT installed")

# --- Example 3: Standard library modules you might not know ---
print("\n--- Lesser-known standard library gems ---")

import collections  # noqa: E402
counter = collections.Counter("mississippi")
print(f"  Counter('mississippi') = {counter}")

import statistics  # noqa: E402
data = [2, 4, 6, 8, 10]
print(f"  statistics.mean({data}) = {statistics.mean(data)}")
print(f"  statistics.stdev({data}) = {statistics.stdev(data):.2f}")

import pathlib  # noqa: E402
current = pathlib.Path(".")
print(f"  pathlib.Path('.').resolve() = {current.resolve()}")


# =====================================================================
# SECTION 2: PIP AND PACKAGE MANAGEMENT
# =====================================================================
"""
========================================================================
  SECTION 2: PIP AND PACKAGE MANAGEMENT
========================================================================

  pip is the standard package installer for Python. It connects
  to PyPI and handles downloading, installing, upgrading, and
  removing packages.

  ESSENTIAL PIP COMMANDS
  -----------------------

  1) Install a package:
       pip install requests

  2) Install a specific version:
       pip install requests==2.31.0

  3) Install minimum version:
       pip install requests>=2.28.0

  4) Upgrade a package:
       pip install --upgrade requests

  5) Uninstall a package:
       pip uninstall requests

  6) List all installed packages:
       pip list

  7) Show details about a package:
       pip show requests

  8) Freeze current packages (for sharing):
       pip freeze

  9) Save dependencies to a file:
       pip freeze > requirements.txt

  10) Install all packages from a file:
       pip install -r requirements.txt


  REQUIREMENTS.TXT
  -----------------
  This is the standard way to share project dependencies.
  It is a plain text file listing packages and versions:

      requests==2.31.0
      numpy==1.26.2
      pandas==2.1.4
      flask>=3.0.0

  Creating one:
      pip freeze > requirements.txt

  Installing from one:
      pip install -r requirements.txt

  WHY? So other developers (or your future self) can recreate
  the exact same environment.


  VIRTUAL ENVIRONMENTS (venv)
  ----------------------------
  A virtual environment is an ISOLATED Python environment.
  Each project gets its own folder of installed packages.

  WHY THEY MATTER:
    - Project A needs requests==2.28.0
    - Project B needs requests==2.31.0
    - Without venv, they fight over the same installation!
    - With venv, each project has its own copy.

  ANALOGY:
    Imagine two chefs sharing ONE kitchen. Chef A wants the
    oven at 180C, Chef B wants it at 220C. Chaos!
    Virtual environments give each chef their own kitchen.

  HOW TO USE:

    # 1. Create a virtual environment
    python -m venv myenv

    # 2. Activate it
    # On Mac/Linux:
    source myenv/bin/activate

    # On Windows:
    myenv\\Scripts\\activate

    # 3. Now pip installs go INTO myenv, not globally
    pip install requests

    # 4. When done, deactivate
    deactivate

  IMPORTANT: Add venv folders to .gitignore!
    echo "myenv/" >> .gitignore

  The venv folder can be HUGE (hundreds of MB) and should
  never be committed to version control. Only commit
  requirements.txt — anyone can recreate the venv from it.


  PIP vs CONDA (Brief)
  ----------------------
    pip:
      - Default Python package manager
      - Installs from PyPI
      - Works everywhere Python works

    conda:
      - Part of Anaconda/Miniconda
      - Can install non-Python packages (C libraries, R, etc.)
      - Has its own environment system
      - Popular in data science

    Rule of thumb:
      - General Python → use pip + venv
      - Data science with complex dependencies → consider conda
========================================================================
"""

print("\n")
print("=" * 60)
print("SECTION 2: pip and Package Management")
print("=" * 60)

# --- Example 1: Simulating what pip commands do ---
print("\n--- Common pip commands (reference, not executed here) ---")
pip_commands = {
    "pip install requests": "Install the requests package",
    "pip install requests==2.31.0": "Install specific version",
    "pip install --upgrade requests": "Upgrade to latest version",
    "pip uninstall requests": "Remove the package",
    "pip list": "Show all installed packages",
    "pip show requests": "Details about one package",
    "pip freeze": "List packages in requirements format",
    "pip freeze > requirements.txt": "Save dependencies to file",
    "pip install -r requirements.txt": "Install from file",
}
for cmd, desc in pip_commands.items():
    print(f"  {cmd}")
    print(f"    -> {desc}\n")

# --- Example 2: Checking pip version programmatically ---
print("--- Checking pip availability from Python ---")
try:
    import pip  # noqa: E402
    print(f"  pip version: {pip.__version__}")
except ImportError:
    print("  pip module not directly importable (this is normal)")

# You can also run pip as a subprocess (safer way):
print("  Tip: Use 'python -m pip install <pkg>' instead of 'pip install'")
print("  This ensures you use the pip for YOUR Python version.")

# --- Example 3: Creating a requirements.txt programmatically ---
print("\n--- Creating a sample requirements.txt ---")
sample_requirements = """\
# This is a sample requirements.txt file
# Lines starting with # are comments

# Web framework
# flask>=3.0.0

# HTTP library
# requests==2.31.0

# Data science
# numpy>=1.26.0
# pandas>=2.1.0

# Testing
# pytest>=7.4.0
"""
print(sample_requirements)
print("  (Above is what a typical requirements.txt looks like)")

# --- Example 4: Virtual environment commands reference ---
print("--- Virtual Environment Quick Reference ---")
venv_steps = [
    ("1. Create",
     "python -m venv myenv"),
    ("2. Activate (Mac/Linux)",
     "source myenv/bin/activate"),
    ("2. Activate (Windows)",
     "myenv\\Scripts\\activate"),
    ("3. Install packages",
     "pip install requests numpy pandas"),
    ("4. Save dependencies",
     "pip freeze > requirements.txt"),
    ("5. Deactivate",
     "deactivate"),
    ("6. Delete environment",
     "rm -rf myenv  (just delete the folder)"),
]
for step, cmd in venv_steps:
    print(f"  {step}:")
    print(f"    $ {cmd}")

# --- Example 5: Check if we are in a virtual environment ---
print("\n--- Are we in a virtual environment right now? ---")
in_venv = hasattr(sys, 'real_prefix') or (
    hasattr(sys, 'base_prefix') and sys.base_prefix != sys.prefix
)
if in_venv:
    print("  YES — you are inside a virtual environment.")
    print(f"  venv prefix: {sys.prefix}")
else:
    print("  NO — you are using the system/global Python.")
    print(f"  Python location: {sys.executable}")


# =====================================================================
# SECTION 3: REQUESTS LIBRARY (HTTP / API)
# =====================================================================
"""
========================================================================
  SECTION 3: THE REQUESTS LIBRARY (HTTP / API)
========================================================================

  The requests library makes HTTP calls simple and readable.
  HTTP is how your browser talks to websites. The two most
  common methods:

    GET  = "Give me data"   (reading a web page, fetching an API)
    POST = "Here is data"   (submitting a form, creating a record)

  Since requests may not be installed, every example below:
    1) Tries to use requests
    2) Falls back to urllib.request (standard library)
    3) Shows the concept even if no network is available

  ANALOGY:
    requests is like ordering food through a nice app (easy).
    urllib is like calling the restaurant directly (works, but
    you have to do more yourself).
========================================================================
"""

print("\n\n")
print("=" * 60)
print("SECTION 3: requests Library (HTTP / API)")
print("=" * 60)

# --- Example 1: Simple GET request ---
print("\n--- Example 1: Simple GET request ---")
print("  Goal: Fetch data from a URL")

# Try with requests first, then fall back to urllib
try:
    import requests as req_lib  # noqa: E402

    print("\n  Using 'requests' library:")
    print("    import requests")
    print("    response = requests.get('https://httpbin.org/get')")
    print("    print(response.status_code)  # 200 = OK")
    print("    print(response.json())       # Parse JSON response")

    # Actual call wrapped in try/except for network errors
    try:
        response = req_lib.get(
            'https://httpbin.org/get',
            timeout=5
        )
        print(f"\n  Status code: {response.status_code}")
        print(f"  Content type: {response.headers.get('Content-Type')}")
        data = response.json()
        print(f"  Origin IP: {data.get('origin', 'unknown')}")
    except Exception as e:
        print(f"\n  Network error (expected if offline): {e}")

except ImportError:
    print("\n  'requests' is NOT installed.")
    print("  Install with: pip install requests")

print("\n  --- Pure Python alternative (urllib) ---")
print("  This always works — no pip install needed:")
print()
print("    import urllib.request")
print("    import json")
print("    url = 'https://httpbin.org/get'")
print("    req = urllib.request.Request(url)")
print("    response = urllib.request.urlopen(req, timeout=5)")
print("    data = json.loads(response.read().decode())")

try:
    url = 'https://httpbin.org/get'
    req = urllib.request.Request(url)
    with urllib.request.urlopen(req, timeout=5) as response:
        raw = response.read().decode('utf-8')
        data = json.loads(raw)
        print(f"\n  [urllib] Status: {response.status}")
        print(f"  [urllib] Origin: {data.get('origin', 'unknown')}")
except Exception as e:
    print(f"\n  Network error (expected if offline): {e}")


# --- Example 2: GET with query parameters ---
print("\n\n--- Example 2: GET with query parameters ---")
print("  Query parameters are the ?key=value parts in URLs.")
print("  Example: https://api.example.com/search?q=python&page=1")

try:
    import requests as req_lib  # noqa: E402

    print("\n  Using requests:")
    print("    params = {'q': 'python', 'page': '1'}")
    print("    r = requests.get(url, params=params)")

    try:
        params = {'name': 'Python', 'level': 'beginner'}
        r = req_lib.get(
            'https://httpbin.org/get',
            params=params,
            timeout=5
        )
        result = r.json()
        print(f"  Full URL: {r.url}")
        print(f"  Args received: {result.get('args', {})}")
    except Exception as e:
        print(f"  Network error: {e}")

except ImportError:
    print("  requests not installed. pip install requests")

# urllib alternative
print("\n  Pure Python alternative:")
print("    params = urllib.parse.urlencode({'q': 'python'})")
print("    url = f'https://httpbin.org/get?{params}'")
params_str = urllib.parse.urlencode(
    {'name': 'Python', 'level': 'beginner'}
)
full_url = f'https://httpbin.org/get?{params_str}'
print(f"  Built URL: {full_url}")


# --- Example 3: POST request ---
print("\n\n--- Example 3: POST request ---")
print("  POST sends data TO the server (like submitting a form).")

try:
    import requests as req_lib  # noqa: E402

    print("\n  Using requests:")
    print("    data = {'username': 'ali', 'score': 95}")
    print("    r = requests.post(url, json=data)")

    try:
        payload = {'username': 'ali', 'score': 95}
        r = req_lib.post(
            'https://httpbin.org/post',
            json=payload,
            timeout=5
        )
        result = r.json()
        print(f"  Status: {r.status_code}")
        print(f"  Server received: {result.get('json', {})}")
    except Exception as e:
        print(f"  Network error: {e}")

except ImportError:
    print("  requests not installed. pip install requests")

print("\n  Pure Python alternative (urllib):")
print("    import urllib.request, json")
print("    data = json.dumps({'user': 'ali'}).encode('utf-8')")
print("    req = urllib.request.Request(url, data=data)")
print("    req.add_header('Content-Type', 'application/json')")
print("    response = urllib.request.urlopen(req)")


# --- Example 4: Response object details ---
print("\n\n--- Example 4: Response object anatomy ---")
print("  When you make a request, you get a Response object:")
print()
print("  response.status_code  -> 200 (OK), 404 (Not Found), etc.")
print("  response.text         -> Raw text content")
print("  response.json()       -> Parsed JSON (if applicable)")
print("  response.headers      -> Response headers (dict-like)")
print("  response.url          -> Final URL (after redirects)")
print("  response.elapsed      -> How long the request took")
print()
print("  Common status codes:")
status_codes = {
    200: "OK — request succeeded",
    201: "Created — new resource was created",
    301: "Moved Permanently — URL changed",
    400: "Bad Request — something wrong with your request",
    401: "Unauthorized — need authentication",
    403: "Forbidden — you don't have permission",
    404: "Not Found — resource doesn't exist",
    500: "Internal Server Error — server broke",
}
for code, meaning in status_codes.items():
    print(f"    {code}: {meaning}")


# --- Example 5: Error handling with requests ---
print("\n\n--- Example 5: Error handling ---")
print("  Always handle errors when making network calls!")

try:
    import requests as req_lib  # noqa: E402

    print("\n  Pattern 1: Check status code manually")
    print("    r = requests.get(url, timeout=10)")
    print("    if r.status_code == 200:")
    print("        data = r.json()")
    print("    else:")
    print("        print(f'Error: {r.status_code}')")
    print()
    print("  Pattern 2: raise_for_status()")
    print("    try:")
    print("        r = requests.get(url, timeout=10)")
    print("        r.raise_for_status()  # Raises if 4xx or 5xx")
    print("        data = r.json()")
    print("    except requests.exceptions.HTTPError as e:")
    print("        print(f'HTTP error: {e}')")
    print("    except requests.exceptions.Timeout:")
    print("        print('Request timed out!')")
    print("    except requests.exceptions.ConnectionError:")
    print("        print('Could not connect!')")

except ImportError:
    print("  requests not installed. pip install requests")

print("\n  Pure Python error handling (urllib):")
print("    try:")
print("        response = urllib.request.urlopen(url, timeout=10)")
print("    except urllib.error.HTTPError as e:")
print("        print(f'HTTP error: {e.code}')")
print("    except urllib.error.URLError as e:")
print("        print(f'URL error: {e.reason}')")


# --- Example 6: Headers and authentication (brief) ---
print("\n\n--- Example 6: Headers and authentication ---")
print("  Headers carry extra info with your request.")
print("  Authentication proves who you are.")
print()
print("  # Custom headers")
print("  headers = {'User-Agent': 'MyApp/1.0',")
print("             'Accept': 'application/json'}")
print("  r = requests.get(url, headers=headers)")
print()
print("  # Basic authentication")
print("  r = requests.get(url, auth=('username', 'password'))")
print()
print("  # API key (common pattern)")
print("  headers = {'Authorization': 'Bearer YOUR_API_KEY'}")
print("  r = requests.get(url, headers=headers)")
print()
print("  NEVER hardcode API keys in your code!")
print("  Use environment variables instead:")
print("    import os")
print("    key = os.environ.get('MY_API_KEY')")


# =====================================================================
# SECTION 4: NUMPY LIBRARY (NUMERICAL COMPUTING)
# =====================================================================
"""
========================================================================
  SECTION 4: NUMPY (NUMERICAL COMPUTING)
========================================================================

  NumPy (Numerical Python) is the foundation of Python's
  scientific computing ecosystem. It provides:
    - Fast, memory-efficient multi-dimensional arrays
    - Vectorized operations (no explicit loops needed)
    - Linear algebra, random numbers, Fourier transforms

  WHY IS IT FAST?
    NumPy arrays are stored as contiguous blocks of memory
    (like C arrays). Operations are implemented in C/Fortran.
    A numpy operation on 1 million numbers can be 100x faster
    than a Python for-loop.

  ANALOGY:
    Python list = a drawer full of individually wrapped items
                  (each item has type info, reference counting, etc.)
    NumPy array = a neatly stacked tray where all items are the
                  same size and type (super efficient to process)

  Since numpy may NOT be installed, every example shows:
    1) The numpy way (in try/except)
    2) The pure Python way (always works)
========================================================================
"""

print("\n\n")
print("=" * 60)
print("SECTION 4: numpy Library (Numerical Computing)")
print("=" * 60)

# --- Example 1: Creating arrays ---
print("\n--- Example 1: Creating arrays ---")

try:
    import numpy as np  # noqa: E402

    print("\n  numpy IS installed! Showing numpy examples.\n")

    # From a list
    arr = np.array([1, 2, 3, 4, 5])
    print(f"  np.array([1,2,3,4,5])     = {arr}")
    print(f"  Type: {type(arr)}, dtype: {arr.dtype}")

    # Special arrays
    zeros = np.zeros(5)
    print(f"  np.zeros(5)               = {zeros}")

    ones = np.ones(4)
    print(f"  np.ones(4)                = {ones}")

    rng = np.arange(0, 10, 2)
    print(f"  np.arange(0, 10, 2)       = {rng}")

    lin = np.linspace(0, 1, 5)
    print(f"  np.linspace(0, 1, 5)      = {lin}")

    # 2D array (matrix)
    matrix = np.array([[1, 2, 3], [4, 5, 6]])
    print(f"  2D array:\n{matrix}")
    print(f"  Shape: {matrix.shape}")

except ImportError:
    print("\n  numpy is NOT installed.")
    print("  Install with: pip install numpy")

print("\n  --- Pure Python equivalents ---")
arr_py = [1, 2, 3, 4, 5]
print(f"  list:       {arr_py}")
zeros_py = [0.0] * 5
print(f"  zeros:      {zeros_py}")
ones_py = [1.0] * 4
print(f"  ones:       {ones_py}")
arange_py = list(range(0, 10, 2))
print(f"  arange:     {arange_py}")
linspace_py = [0 + i * (1 - 0) / 4 for i in range(5)]
print(f"  linspace:   {linspace_py}")
matrix_py = [[1, 2, 3], [4, 5, 6]]
print(f"  2D list:    {matrix_py}")


# --- Example 2: Array operations (vectorized) ---
print("\n\n--- Example 2: Vectorized operations ---")
print("  numpy lets you do math on entire arrays at once!")
print("  No loops needed — this is called 'vectorization'.")

try:
    import numpy as np  # noqa: E402

    a = np.array([10, 20, 30, 40, 50])
    b = np.array([1, 2, 3, 4, 5])

    print(f"\n  a = {a}")
    print(f"  b = {b}")
    print(f"  a + b     = {a + b}")
    print(f"  a - b     = {a - b}")
    print(f"  a * b     = {a * b}")
    print(f"  a / b     = {a / b}")
    print(f"  a ** 2    = {a ** 2}")
    print(f"  a > 25    = {a > 25}")
    print(f"  a[a > 25] = {a[a > 25]}  (boolean indexing!)")

except ImportError:
    print("  numpy not installed. pip install numpy")

print("\n  --- Pure Python equivalents ---")
a_py = [10, 20, 30, 40, 50]
b_py = [1, 2, 3, 4, 5]
print(f"  a = {a_py}")
print(f"  b = {b_py}")
add_py = [x + y for x, y in zip(a_py, b_py)]
print(f"  a + b     = {add_py}")
sub_py = [x - y for x, y in zip(a_py, b_py)]
print(f"  a - b     = {sub_py}")
mul_py = [x * y for x, y in zip(a_py, b_py)]
print(f"  a * b     = {mul_py}")
div_py = [x / y for x, y in zip(a_py, b_py)]
print(f"  a / b     = {div_py}")
pow_py = [x ** 2 for x in a_py]
print(f"  a ** 2    = {pow_py}")
gt_py = [x > 25 for x in a_py]
print(f"  a > 25    = {gt_py}")
filt_py = [x for x in a_py if x > 25]
print(f"  a[a > 25] = {filt_py}")


# --- Example 3: Useful numpy functions ---
print("\n\n--- Example 3: Statistical functions ---")

try:
    import numpy as np  # noqa: E402

    data = np.array([23, 45, 12, 67, 34, 89, 56, 78])
    print(f"\n  data = {data}")
    print(f"  np.sum(data)   = {np.sum(data)}")
    print(f"  np.mean(data)  = {np.mean(data):.2f}")
    print(f"  np.std(data)   = {np.std(data):.2f}")
    print(f"  np.min(data)   = {np.min(data)}")
    print(f"  np.max(data)   = {np.max(data)}")
    print(f"  np.median(data)= {np.median(data):.2f}")
    print(f"  np.sort(data)  = {np.sort(data)}")

except ImportError:
    print("  numpy not installed. pip install numpy")

print("\n  --- Pure Python equivalents ---")
import statistics  # noqa: E402
data_py = [23, 45, 12, 67, 34, 89, 56, 78]
print(f"  data = {data_py}")
print(f"  sum(data)             = {sum(data_py)}")
print(f"  mean                  = {statistics.mean(data_py):.2f}")
print(f"  stdev                 = {statistics.stdev(data_py):.2f}")
print(f"  min(data)             = {min(data_py)}")
print(f"  max(data)             = {max(data_py)}")
print(f"  median                = {statistics.median(data_py):.2f}")
print(f"  sorted(data)          = {sorted(data_py)}")


# --- Example 4: Reshaping arrays ---
print("\n\n--- Example 4: Reshaping arrays ---")

try:
    import numpy as np  # noqa: E402

    arr = np.arange(1, 13)
    print(f"\n  Original: {arr}  (shape: {arr.shape})")

    reshaped = arr.reshape(3, 4)
    print(f"  Reshaped to 3x4:\n{reshaped}")

    reshaped2 = arr.reshape(4, 3)
    print(f"  Reshaped to 4x3:\n{reshaped2}")

    flat = reshaped.flatten()
    print(f"  Flattened back: {flat}")

except ImportError:
    print("  numpy not installed. pip install numpy")

print("\n  --- Pure Python equivalents ---")
arr_py = list(range(1, 13))
print(f"  Original: {arr_py}")

# Reshape to 3x4
rows, cols = 3, 4
reshaped_py = [
    arr_py[i * cols:(i + 1) * cols]
    for i in range(rows)
]
print(f"  Reshaped 3x4: {reshaped_py}")

# Flatten
flat_py = [item for row in reshaped_py for item in row]
print(f"  Flattened:    {flat_py}")


# --- Example 5: Speed comparison ---
print("\n\n--- Example 5: Speed comparison ---")
print("  Let's see why numpy is worth installing!")

SIZE = 100_000

# Pure Python
start = time.time()
list_a = list(range(SIZE))
list_b = list(range(SIZE))
list_result = [a + b for a, b in zip(list_a, list_b)]
py_time = time.time() - start
print(f"\n  Pure Python: {SIZE:,} additions in {py_time:.4f}s")

try:
    import numpy as np  # noqa: E402

    start = time.time()
    np_a = np.arange(SIZE)
    np_b = np.arange(SIZE)
    np_result = np_a + np_b
    np_time = time.time() - start
    print(f"  NumPy:       {SIZE:,} additions in {np_time:.4f}s")

    if np_time > 0:
        speedup = py_time / np_time
        print(f"  NumPy is ~{speedup:.1f}x faster!")

except ImportError:
    print("  numpy not installed — can't compare.")
    print("  Install with: pip install numpy")


# =====================================================================
# SECTION 5: PANDAS LIBRARY (DATA ANALYSIS)
# =====================================================================
"""
========================================================================
  SECTION 5: PANDAS (DATA ANALYSIS)
========================================================================

  pandas is "Excel for Python". It provides two main data
  structures:

    Series    = 1D labeled array (like one column in Excel)
    DataFrame = 2D labeled table (like an entire spreadsheet)

  With pandas you can:
    - Load CSV, Excel, JSON, SQL data
    - Filter, sort, group, and aggregate data
    - Handle missing values
    - Merge and join tables
    - Create pivot tables

  ANALOGY:
    If your data is in a spreadsheet and you find yourself
    doing repetitive tasks (filter this, sum that, merge these
    two sheets), pandas automates ALL of it with a few lines
    of Python.

  Since pandas may NOT be installed, every example also shows
  how to achieve the same thing with pure Python dicts/lists.
========================================================================
"""

print("\n\n")
print("=" * 60)
print("SECTION 5: pandas Library (Data Analysis)")
print("=" * 60)

# Sample data we'll use throughout
students_data = {
    'name': ['Ali', 'Ayse', 'Mehmet', 'Zeynep', 'Can'],
    'age': [22, 25, 21, 24, 23],
    'grade': [85, 92, 78, 95, 88],
    'city': ['Istanbul', 'Ankara', 'Izmir', 'Istanbul', 'Ankara'],
}

# --- Example 1: Creating a DataFrame ---
print("\n--- Example 1: Creating a DataFrame ---")

try:
    import pandas as pd  # noqa: E402

    df = pd.DataFrame(students_data)
    print("\n  pandas DataFrame:")
    print(df.to_string(index=True))
    print(f"\n  Shape: {df.shape} (5 rows, 4 columns)")
    print(f"  Columns: {list(df.columns)}")
    print(f"  Data types:\n{df.dtypes}")

except ImportError:
    print("\n  pandas is NOT installed.")
    print("  Install with: pip install pandas")

print("\n  --- Pure Python equivalent ---")
print("  Data as dict of lists:")
for key, values in students_data.items():
    print(f"    {key}: {values}")
print(f"  Number of rows: {len(students_data['name'])}")
print(f"  Columns: {list(students_data.keys())}")


# --- Example 2: Basic operations ---
print("\n\n--- Example 2: Basic operations ---")

try:
    import pandas as pd  # noqa: E402
    df = pd.DataFrame(students_data)

    print("\n  df.head(3):  (first 3 rows)")
    print(df.head(3).to_string())

    print("\n  df.tail(2):  (last 2 rows)")
    print(df.tail(2).to_string())

    print("\n  df.describe():  (summary statistics)")
    print(df.describe().to_string())

except ImportError:
    print("  pandas not installed. pip install pandas")

print("\n  --- Pure Python equivalents ---")
names = students_data['name']
grades = students_data['grade']
print(f"  First 3: {names[:3]}")
print(f"  Last 2:  {names[-2:]}")
print("  Grade stats:")
print(f"    count = {len(grades)}")
print(f"    mean  = {sum(grades) / len(grades):.1f}")
print(f"    min   = {min(grades)}")
print(f"    max   = {max(grades)}")


# --- Example 3: Selecting and filtering ---
print("\n\n--- Example 3: Selecting and filtering ---")

try:
    import pandas as pd  # noqa: E402
    df = pd.DataFrame(students_data)

    print("\n  Select one column: df['name']")
    print(f"  {list(df['name'])}")

    print("\n  Select multiple: df[['name', 'grade']]")
    print(df[['name', 'grade']].to_string())

    print("\n  Filter: df[df['grade'] > 85]")
    high = df[df['grade'] > 85]
    print(high.to_string())

    print("\n  Filter: df[df['city'] == 'Istanbul']")
    ist = df[df['city'] == 'Istanbul']
    print(ist.to_string())

except ImportError:
    print("  pandas not installed. pip install pandas")

print("\n  --- Pure Python equivalents ---")
print(f"  Names: {students_data['name']}")

# Filter grade > 85
high_py = [
    (n, g)
    for n, g in zip(
        students_data['name'],
        students_data['grade']
    )
    if g > 85
]
print(f"  Grade > 85: {high_py}")

# Filter city == Istanbul
ist_py = [
    (n, c)
    for n, c in zip(
        students_data['name'],
        students_data['city']
    )
    if c == 'Istanbul'
]
print(f"  City=Istanbul: {ist_py}")


# --- Example 4: GroupBy ---
print("\n\n--- Example 4: GroupBy (aggregate by category) ---")
print("  GroupBy is like pivot tables in Excel!")

try:
    import pandas as pd  # noqa: E402
    df = pd.DataFrame(students_data)

    print("\n  df.groupby('city')['grade'].mean():")
    grouped = df.groupby('city')['grade'].mean()
    print(grouped.to_string())

    print("\n  df.groupby('city')['grade'].agg(['mean','min','max']):")
    agg = df.groupby('city')['grade'].agg(['mean', 'min', 'max'])
    print(agg.to_string())

except ImportError:
    print("  pandas not installed. pip install pandas")

print("\n  --- Pure Python equivalent ---")
from collections import defaultdict  # noqa: E402
city_grades = defaultdict(list)
for city, grade in zip(
    students_data['city'],
    students_data['grade']
):
    city_grades[city].append(grade)

print("  Average grade by city:")
for city, grades_list in sorted(city_grades.items()):
    avg = sum(grades_list) / len(grades_list)
    print(f"    {city}: {avg:.1f}")


# --- Example 5: Reading and writing CSV ---
print("\n\n--- Example 5: Reading and writing CSV ---")
print("  pandas makes CSV handling trivial:")
print()
print("  # Read a CSV file")
print("  df = pd.read_csv('data.csv')")
print()
print("  # Write to CSV")
print("  df.to_csv('output.csv', index=False)")
print()
print("  # Read with options")
print("  df = pd.read_csv('data.csv',")
print("                    sep=';',          # delimiter")
print("                    encoding='utf-8', # encoding")
print("                    header=0)         # header row")

print("\n  --- Pure Python equivalent ---")
import csv  # noqa: E402

# Write CSV
csv_filename = '/tmp/sample_students.csv'
try:
    with open(csv_filename, 'w', newline='') as f:
        writer = csv.writer(f)
        writer.writerow(students_data.keys())
        rows = zip(*students_data.values())
        writer.writerows(rows)
    print(f"  Wrote CSV to {csv_filename}")

    # Read CSV
    with open(csv_filename, 'r') as f:
        reader = csv.DictReader(f)
        for row in reader:
            print(f"    {dict(row)}")

    # Clean up
    os.remove(csv_filename)
    print("  (Cleaned up temp file)")
except Exception as e:
    print(f"  CSV example error: {e}")


# =====================================================================
# SECTION 6: OTHER POPULAR LIBRARIES (BRIEF OVERVIEW)
# =====================================================================
"""
========================================================================
  SECTION 6: OTHER POPULAR LIBRARIES (BRIEF OVERVIEW)
========================================================================

  The Python ecosystem is vast. Here are some of the most
  popular libraries you should know about:
========================================================================
"""

print("\n\n")
print("=" * 60)
print("SECTION 6: Other Popular Libraries (Overview)")
print("=" * 60)

popular_libraries = [
    {
        "name": "matplotlib / seaborn",
        "category": "Data Visualization",
        "install": "pip install matplotlib seaborn",
        "description": (
            "matplotlib is the foundational plotting library for "
            "Python. It can create line plots, bar charts, scatter "
            "plots, histograms, and much more. seaborn builds on "
            "top of matplotlib with a higher-level interface and "
            "beautiful default styles. Use these when you need to "
            "create charts and visualizations from your data."
        ),
    },
    {
        "name": "flask / django",
        "category": "Web Development",
        "install": "pip install flask  (or)  pip install django",
        "description": (
            "Flask is a lightweight web framework — great for "
            "small to medium web apps and APIs. Django is a "
            "full-featured framework with built-in admin, ORM, "
            "authentication, and more — ideal for large "
            "applications. Use Flask when you want flexibility "
            "and simplicity. Use Django when you want batteries "
            "included."
        ),
    },
    {
        "name": "scikit-learn",
        "category": "Machine Learning",
        "install": "pip install scikit-learn",
        "description": (
            "scikit-learn provides simple and efficient tools for "
            "machine learning: classification, regression, "
            "clustering, dimensionality reduction, and model "
            "evaluation. It has a consistent API — .fit(), "
            ".predict(), .score() — making it easy to try "
            "different algorithms. Use it when you want to add "
            "predictions or pattern recognition to your project."
        ),
    },
    {
        "name": "beautifulsoup4",
        "category": "Web Scraping",
        "install": "pip install beautifulsoup4",
        "description": (
            "Beautiful Soup parses HTML and XML documents, making "
            "it easy to extract data from web pages. Combined "
            "with requests, you can download a page and then "
            "search for specific elements by tag, class, or id. "
            "Use it when you need to extract structured data "
            "from websites (always check the site's robots.txt "
            "and terms of service first!)."
        ),
    },
    {
        "name": "pytest",
        "category": "Testing",
        "install": "pip install pytest",
        "description": (
            "pytest is the most popular testing framework for "
            "Python. It discovers test functions automatically, "
            "provides clear failure reports, and supports fixtures "
            "for setup/teardown. Use it to write automated tests "
            "for your code — this is essential for any serious "
            "project. Just write functions starting with 'test_' "
            "and run 'pytest' from the command line."
        ),
    },
]

for i, lib in enumerate(popular_libraries, 1):
    print(f"\n  {i}. {lib['name']} ({lib['category']})")
    print(f"     Install: {lib['install']}")
    # Word-wrap the description
    desc = lib['description']
    words = desc.split()
    line = "     "
    for word in words:
        if len(line) + len(word) + 1 > 70:
            print(line)
            line = "     " + word
        else:
            line += " " + word if line.strip() else word
    if line.strip():
        print(line)


# =====================================================================
# EXERCISES
# =====================================================================
"""
========================================================================
  EXERCISES
========================================================================
"""

print("\n\n")
print("=" * 60)
print("EXERCISES")
print("=" * 60)

print("""
  Exercise 1: Package Explorer
  ----------------------------
  Write a function that takes a list of package names and
  returns a dict showing which ones are installed and which
  are not. Use __import__() in a try/except.

  Example:
    check_packages(['os', 'requests', 'numpy', 'fake_pkg'])
    -> {'os': True, 'requests': False, 'numpy': False,
        'fake_pkg': False}
""")


def check_packages(package_names):
    """Check which packages are installed."""
    results = {}
    for name in package_names:
        try:
            __import__(name)
            results[name] = True
        except ImportError:
            results[name] = False
    return results


# Test Exercise 1
test_packages = ['os', 'sys', 'json', 'requests', 'numpy', 'fake_pkg']
result = check_packages(test_packages)
print("  Exercise 1 result:")
for pkg, installed in result.items():
    status = "Installed" if installed else "NOT installed"
    print(f"    {pkg}: {status}")


print("""
  Exercise 2: Pure Python DataFrame
  -----------------------------------
  Create a class SimpleDataFrame that stores data as a dict
  of lists (like pandas). Implement:
    - __init__(self, data) where data is a dict of lists
    - head(n) — return first n rows as list of dicts
    - filter_by(column, value) — return rows where col == value
    - column_mean(column) — return mean of numeric column
""")


class SimpleDataFrame:
    """A minimal DataFrame implementation in pure Python."""

    def __init__(self, data):
        self.data = data
        self.columns = list(data.keys())
        self.n_rows = len(next(iter(data.values())))

    def head(self, n=5):
        """Return the first n rows as a list of dicts."""
        n = min(n, self.n_rows)
        rows = []
        for i in range(n):
            row = {col: self.data[col][i] for col in self.columns}
            rows.append(row)
        return rows

    def filter_by(self, column, value):
        """Return rows where column equals value."""
        result = {col: [] for col in self.columns}
        for i in range(self.n_rows):
            if self.data[column][i] == value:
                for col in self.columns:
                    result[col].append(self.data[col][i])
        return SimpleDataFrame(result)

    def column_mean(self, column):
        """Return the mean of a numeric column."""
        values = self.data[column]
        return sum(values) / len(values)


# Test Exercise 2
sdf = SimpleDataFrame(students_data)
print("  Exercise 2 results:")
print(f"  head(2):  {sdf.head(2)}")
filtered = sdf.filter_by('city', 'Istanbul')
print(f"  Istanbul: {filtered.head(10)}")
print(f"  Mean grade: {sdf.column_mean('grade'):.1f}")


print("""
  Exercise 3: URL Builder
  -------------------------
  Write a function build_api_url(base_url, **params) that
  builds a URL with query parameters using urllib.parse.

  Example:
    build_api_url('https://api.example.com/search',
                  q='python', page=1, limit=10)
    -> 'https://api.example.com/search?q=python&page=1&limit=10'
""")


def build_api_url(base_url, **params):
    """Build a URL with query parameters."""
    if not params:
        return base_url
    query_string = urllib.parse.urlencode(params)
    return f"{base_url}?{query_string}"


# Test Exercise 3
url = build_api_url(
    'https://api.example.com/search',
    q='python',
    page=1,
    limit=10
)
print(f"  Exercise 3 result: {url}")


print("""
  Exercise 4: Statistics Without Numpy
  --------------------------------------
  Write pure Python functions to calculate:
    - mean(numbers)
    - std_dev(numbers)  (standard deviation)
    - normalize(numbers) — scale each value to 0-1 range
""")


def mean(numbers):
    """Calculate the arithmetic mean."""
    return sum(numbers) / len(numbers)


def std_dev(numbers):
    """Calculate population standard deviation."""
    avg = mean(numbers)
    variance = sum((x - avg) ** 2 for x in numbers) / len(numbers)
    return math.sqrt(variance)


def normalize(numbers):
    """Normalize values to 0-1 range (min-max scaling)."""
    min_val = min(numbers)
    max_val = max(numbers)
    if max_val == min_val:
        return [0.0] * len(numbers)
    return [(x - min_val) / (max_val - min_val) for x in numbers]


# Test Exercise 4
test_data = [10, 20, 30, 40, 50]
print("  Exercise 4 results:")
print(f"  Data: {test_data}")
print(f"  Mean: {mean(test_data)}")
print(f"  Std Dev: {std_dev(test_data):.2f}")
print(f"  Normalized: {normalize(test_data)}")


print("""
  Exercise 5: Requirements File Parser
  ---------------------------------------
  Write a function parse_requirements(text) that parses a
  requirements.txt string and returns a list of dicts with
  'package' and 'version' keys.

  Example input:
    "requests==2.31.0\\nnumpy>=1.26.0\\npandas\\n# comment"

  Expected output:
    [{'package': 'requests', 'version': '==2.31.0'},
     {'package': 'numpy', 'version': '>=1.26.0'},
     {'package': 'pandas', 'version': None}]
""")


def parse_requirements(text):
    """Parse a requirements.txt string into structured data."""
    result = []
    for line in text.strip().split('\n'):
        line = line.strip()
        # Skip empty lines and comments
        if not line or line.startswith('#'):
            continue
        # Find version specifier
        for op in ['==', '>=', '<=', '!=', '~=', '>', '<']:
            if op in line:
                idx = line.index(op)
                package = line[:idx].strip()
                version = line[idx:].strip()
                result.append({
                    'package': package,
                    'version': version,
                })
                break
        else:
            # No version specifier
            result.append({
                'package': line,
                'version': None,
            })
    return result


# Test Exercise 5
req_text = """
requests==2.31.0
numpy>=1.26.0
pandas
# This is a comment
flask~=3.0.0
pytest
"""
parsed = parse_requirements(req_text)
print("  Exercise 5 results:")
for p in parsed:
    ver = p['version'] if p['version'] else '(any version)'
    print(f"    {p['package']:15s} {ver}")


# =====================================================================
# SUMMARY
# =====================================================================
print("\n\n")
print("=" * 60)
print("LESSON 19 SUMMARY")
print("=" * 60)
print("""
  KEY TAKEAWAYS:

  1. STANDARD vs EXTERNAL LIBRARIES
     - Standard library: always available (os, sys, json, math)
     - External: must be installed (requests, numpy, pandas)
     - PyPI is the repository; pip is the installer

  2. PACKAGE MANAGEMENT
     - pip install/uninstall/list/freeze
     - requirements.txt for reproducible environments
     - Virtual environments (venv) isolate project dependencies
     - ALWAYS use venvs for real projects!

  3. REQUESTS (HTTP)
     - GET to fetch data, POST to send data
     - response.status_code, .json(), .text
     - Always handle errors (timeout, network, HTTP errors)
     - urllib.request is the stdlib fallback

  4. NUMPY (Numerical Computing)
     - Arrays are faster than lists for math
     - Vectorized operations — no loops needed
     - Statistical functions: mean, std, min, max
     - Pure Python works fine for small data

  5. PANDAS (Data Analysis)
     - DataFrame = spreadsheet in Python
     - Filter, group, aggregate with one-liners
     - Read/write CSV, Excel, JSON
     - Pure Python dicts/lists for small datasets

  6. ECOSYSTEM
     - matplotlib for visualization
     - flask/django for web development
     - scikit-learn for machine learning
     - beautifulsoup4 for web scraping
     - pytest for testing

  NEXT LESSON: Threading and Multiprocessing!
""")
