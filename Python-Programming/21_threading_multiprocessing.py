"""
========================================================================
  DERS 20: MULTITHREADING AND MULTIPROCESSING
========================================================================

  In this lesson, you will learn:
    - Why concurrency matters and when to use it
    - Threading for I/O-bound tasks
    - concurrent.futures for easier parallelism
    - Multiprocessing for CPU-bound tasks
    - When to use threading vs multiprocessing vs asyncio
    - Practical examples with real patterns

  Real-World Analogy:
    Imagine a restaurant kitchen:
    - SEQUENTIAL: One cook does everything — chops, cooks, plates.
      The next order waits until the first is completely done.
    - CONCURRENT (threading): One cook starts soup, then while it
      simmers, starts chopping salad. One person, switching tasks.
    - PARALLEL (multiprocessing): Three cooks each prepare a
      different dish at the same time. True simultaneous work.

  THE CRITICAL DISTINCTION:
    - I/O-bound tasks: waiting for files, networks, databases
      -> Use THREADING (or asyncio)
    - CPU-bound tasks: heavy math, image processing, encryption
      -> Use MULTIPROCESSING
========================================================================
"""

# =====================================================================
# Imports (all standard library — no pip install needed)
# =====================================================================
import math
import multiprocessing
import os
import queue
import random
import sys
import threading
import time
from concurrent.futures import (
    ProcessPoolExecutor,
    ThreadPoolExecutor,
    as_completed,
)
from multiprocessing import Value


# =====================================================================
# SECTION 1: WHY CONCURRENCY?
# =====================================================================
"""
========================================================================
  SECTION 1: WHY CONCURRENCY?
========================================================================

  Programs often spend time WAITING:
    - Waiting for a file to download
    - Waiting for a database query to return
    - Waiting for user input
    - Waiting for a web API to respond

  During that wait time, the CPU is idle. Concurrency lets us
  USE that idle time productively.

  THREE TYPES OF EXECUTION:
  --------------------------

  SEQUENTIAL (one thing at a time):
    Task A: |████████████|
    Task B:               |████████████|
    Task C:                             |████████████|
    Total: 36 seconds

  CONCURRENT (interleaved, one CPU):
    Task A: |████|    |████|    |████|
    Task B:      |████|    |████|    |████|
    Total: ~24 seconds (tasks overlap during wait times)

  PARALLEL (simultaneous, multiple CPUs):
    Task A: |████████████|
    Task B: |████████████|
    Task C: |████████████|
    Total: 12 seconds

  THE GIL (GLOBAL INTERPRETER LOCK):
  ------------------------------------
  Python has a lock called the GIL that prevents multiple
  threads from executing Python bytecode simultaneously.

  What this means:
    - Threads CAN run concurrently for I/O (waiting)
    - Threads CANNOT run simultaneously for CPU work
    - For CPU-heavy work, use multiprocessing instead

  ANALOGY:
    The GIL is like a microphone at a meeting. Only one person
    can speak at a time. But if someone is "on hold" (I/O),
    they pass the microphone to someone else. For actual
    simultaneous talking (CPU work), you need separate rooms
    (separate processes).

  CPU-BOUND vs I/O-BOUND:
  -------------------------
  I/O-bound: program spends most time waiting
    Examples: web requests, file reads, database queries
    Solution: threading (share one CPU, take turns waiting)

  CPU-bound: program spends most time computing
    Examples: math calculations, image processing, encryption
    Solution: multiprocessing (use multiple CPUs)
========================================================================
"""

print("=" * 60)
print("SECTION 1: Why Concurrency?")
print("=" * 60)

# System information relevant to concurrency
print(f"\n  Platform:   {sys.platform}")
print(f"  PID:        {os.getpid()}")
print(f"  CPU count:  {multiprocessing.cpu_count()}")

# --- Example 1: Sequential execution is slow ---
print("\n--- Example 1: Sequential execution ---")
print("  Simulating 5 'downloads' that each take 0.3 seconds...")


def fake_download(file_id):
    """Simulate downloading a file (I/O-bound task)."""
    time.sleep(0.3)
    return f"file_{file_id}.txt"


start = time.time()
results_seq = []
for i in range(5):
    result = fake_download(i)
    results_seq.append(result)
elapsed_seq = time.time() - start

print(f"  Downloaded: {results_seq}")
print(f"  Sequential time: {elapsed_seq:.2f}s")
print("  (5 files x 0.3s = ~1.5s, as expected)")


# --- Example 2: CPU-bound vs I/O-bound demonstration ---
print("\n--- Example 2: CPU-bound vs I/O-bound ---")


def cpu_task():
    """A CPU-bound task: heavy computation."""
    total = 0
    for i in range(500_000):
        total += math.sqrt(i) * math.sin(i)
    return total


def io_task():
    """An I/O-bound task: waiting."""
    time.sleep(0.3)
    return "done"


# Time CPU task
start = time.time()
cpu_task()
cpu_time = time.time() - start
print(f"  CPU-bound task took: {cpu_time:.3f}s (computing)")

# Time I/O task
start = time.time()
io_task()
io_time = time.time() - start
print(f"  I/O-bound task took: {io_time:.3f}s (mostly waiting)")

print()
print("  Key insight:")
print("    CPU-bound -> the processor is BUSY the whole time")
print("    I/O-bound -> the processor is IDLE, waiting")
print("    Threading helps with I/O (use idle time)")
print("    Multiprocessing helps with CPU (more processors)")


# --- Example 3: Visualizing the difference ---
print("\n--- Example 3: Why threading helps I/O ---")
print("  Imagine 3 web requests, each takes 0.3s:")
print()
print("  Sequential:")
print("    Request 1: |===wait===|")
print("    Request 2:             |===wait===|")
print("    Request 3:                         |===wait===|")
print("    Total: ~0.9s")
print()
print("  Threaded:")
print("    Request 1: |===wait===|")
print("    Request 2: |===wait===|")
print("    Request 3: |===wait===|")
print("    Total: ~0.3s (all waiting at the same time!)")


# =====================================================================
# SECTION 2: THREADING (FOR I/O-BOUND TASKS)
# =====================================================================
"""
========================================================================
  SECTION 2: THREADING (FOR I/O-BOUND TASKS)
========================================================================

  The threading module lets you run functions in separate threads.
  Threads share the same memory space (same process).

  ANALOGY:
    One person making multiple phone calls. While waiting for
    Person A to pick up, you dial Person B. While waiting for
    both, you dial Person C. You are one person (one CPU), but
    you are handling multiple calls concurrently.

  KEY CONCEPTS:
    - Thread: a separate flow of execution
    - target: the function the thread will run
    - args: arguments to pass to that function
    - start(): begin the thread
    - join(): wait for the thread to finish
    - daemon: thread that dies when the main program exits
========================================================================
"""

print("\n\n")
print("=" * 60)
print("SECTION 2: Threading (I/O-bound)")
print("=" * 60)

# --- Example 1: Basic threading ---
print("\n--- Example 1: Basic threading ---")


def download_file(file_name, seconds):
    """Simulate downloading a file."""
    thread_name = threading.current_thread().name
    print(f"  [{thread_name}] Starting download: {file_name}")
    time.sleep(seconds)
    print(f"  [{thread_name}] Finished download: {file_name}")
    return file_name


# Sequential version
print("\n  SEQUENTIAL version:")
start = time.time()
download_file("report.pdf", 0.3)
download_file("image.png", 0.2)
download_file("data.csv", 0.4)
seq_time = time.time() - start
print(f"  Sequential total: {seq_time:.2f}s\n")

# Threaded version
print("  THREADED version:")
start = time.time()

thread1 = threading.Thread(
    target=download_file,
    args=("report.pdf", 0.3),
    name="Thread-1"
)
thread2 = threading.Thread(
    target=download_file,
    args=("image.png", 0.2),
    name="Thread-2"
)
thread3 = threading.Thread(
    target=download_file,
    args=("data.csv", 0.4),
    name="Thread-3"
)

# Start all threads
thread1.start()
thread2.start()
thread3.start()

# Wait for all to finish
thread1.join()
thread2.join()
thread3.join()

threaded_time = time.time() - start
print(f"  Threaded total: {threaded_time:.2f}s")
print(f"  Speedup: {seq_time / threaded_time:.1f}x faster!")


# --- Example 2: Threading with a list of tasks ---
print("\n\n--- Example 2: Threading with many tasks ---")


def process_item(item_id):
    """Simulate processing an item (e.g., API call)."""
    time.sleep(0.15)  # Simulate I/O wait
    return item_id * 10


# Sequential
start = time.time()
results_seq = [process_item(i) for i in range(8)]
seq_time = time.time() - start
print(f"  Sequential: {results_seq}")
print(f"  Time: {seq_time:.2f}s")

# Threaded — collecting results requires some care
results_threaded = [None] * 8


def process_and_store(item_id, index, results_list):
    """Process an item and store the result."""
    result = process_item(item_id)
    results_list[index] = result


start = time.time()
threads = []
for i in range(8):
    t = threading.Thread(
        target=process_and_store,
        args=(i, i, results_threaded)
    )
    threads.append(t)
    t.start()

for t in threads:
    t.join()

threaded_time = time.time() - start
print(f"  Threaded:   {results_threaded}")
print(f"  Time: {threaded_time:.2f}s")
print(f"  Speedup: {seq_time / threaded_time:.1f}x faster!")


# --- Example 3: Daemon threads ---
print("\n\n--- Example 3: Daemon threads ---")
print("  A daemon thread is killed when the main program exits.")
print("  Use for background tasks that don't need to finish.")


def background_monitor():
    """Simulate a background monitoring task."""
    for i in range(3):
        print(f"  [Daemon] Monitor tick {i + 1}")
        time.sleep(0.1)
    print("  [Daemon] Monitor finished")


daemon = threading.Thread(
    target=background_monitor,
    daemon=True,
    name="MonitorDaemon"
)
daemon.start()
time.sleep(0.35)  # Let it run a bit
print("  Main thread continuing...")
# daemon will be killed when main program exits (if it hasn't finished)


# --- Example 4: Race conditions and why they're dangerous ---
print("\n\n--- Example 4: Race conditions (THE BIG DANGER) ---")
print("  When threads share data without protection, BAD things")
print("  happen. This is called a 'race condition'.")
print()
print("  ANALOGY: Two people updating a shared bank balance.")
print("  Person A reads $100. Person B reads $100.")
print("  Person A adds $50, writes $150.")
print("  Person B adds $30, writes $130.")
print("  The $50 from Person A is LOST!")

# Demonstrate the problem
unsafe_counter = 0


def increment_unsafe(n):
    """Increment a shared counter WITHOUT a lock."""
    global unsafe_counter
    for _ in range(n):
        # This looks atomic but ISN'T:
        # 1. Read unsafe_counter
        # 2. Add 1
        # 3. Write back
        # Another thread can read between steps 1 and 3!
        current = unsafe_counter
        current += 1
        unsafe_counter = current


unsafe_counter = 0
threads = []
for _ in range(4):
    t = threading.Thread(target=increment_unsafe, args=(10000,))
    threads.append(t)
    t.start()

for t in threads:
    t.join()

print(f"\n  Without lock: counter = {unsafe_counter}")
print(f"  Expected: {4 * 10000}")
print(f"  Lost updates: {4 * 10000 - unsafe_counter}")
if unsafe_counter != 40000:
    print("  BUG! Race condition caused lost updates!")
else:
    print("  (Got lucky this time, but it CAN fail!)")


# --- Example 5: Fixing race conditions with Lock ---
print("\n\n--- Example 5: Fixing with Lock ---")
print("  A Lock ensures only ONE thread accesses shared data")
print("  at a time. Like a bathroom lock — one person at a time.")

safe_counter = 0
counter_lock = threading.Lock()


def increment_safe(n):
    """Increment a shared counter WITH a lock."""
    global safe_counter
    for _ in range(n):
        with counter_lock:  # Only one thread at a time here
            safe_counter += 1


safe_counter = 0
threads = []
for _ in range(4):
    t = threading.Thread(target=increment_safe, args=(10000,))
    threads.append(t)
    t.start()

for t in threads:
    t.join()

print(f"  With lock: counter = {safe_counter}")
print(f"  Expected: {4 * 10000}")
print(f"  Correct: {safe_counter == 40000}")


# --- Example 6: Using a queue for thread-safe communication ---
print("\n\n--- Example 6: Thread-safe Queue ---")
print("  queue.Queue is designed for passing data between threads.")
print("  It handles all the locking internally.")

result_queue = queue.Queue()


def worker(task_id, q):
    """Do some work and put the result in the queue."""
    time.sleep(0.1)
    result = f"Result from task {task_id}"
    q.put((task_id, result))


threads = []
for i in range(5):
    t = threading.Thread(target=worker, args=(i, result_queue))
    threads.append(t)
    t.start()

for t in threads:
    t.join()

print("  Results from queue:")
while not result_queue.empty():
    task_id, result = result_queue.get()
    print(f"    Task {task_id}: {result}")


# =====================================================================
# SECTION 3: CONCURRENT.FUTURES (HIGH-LEVEL INTERFACE)
# =====================================================================
"""
========================================================================
  SECTION 3: CONCURRENT.FUTURES (HIGH-LEVEL INTERFACE)
========================================================================

  The concurrent.futures module provides a HIGH-LEVEL interface
  for threading and multiprocessing. It's much easier to use
  than raw threads!

  KEY CLASSES:
    ThreadPoolExecutor  — pool of threads (for I/O-bound)
    ProcessPoolExecutor — pool of processes (for CPU-bound)

  Both have the same interface:
    executor.submit(fn, *args)  — submit one task
    executor.map(fn, iterable)  — apply fn to many inputs
    as_completed(futures)       — get results as they finish

  ANALOGY:
    Raw threading = hiring individual workers one by one
    ThreadPoolExecutor = calling a temp agency that manages
    a pool of workers for you. Much simpler!
========================================================================
"""

print("\n\n")
print("=" * 60)
print("SECTION 3: concurrent.futures (High-Level)")
print("=" * 60)

# --- Example 1: ThreadPoolExecutor basic usage ---
print("\n--- Example 1: ThreadPoolExecutor ---")


def fetch_url(url):
    """Simulate fetching a URL."""
    time.sleep(0.2)  # Simulate network delay
    return f"Content from {url} ({len(url)} chars in URL)"


urls = [
    "https://example.com/page1",
    "https://example.com/page2",
    "https://example.com/page3",
    "https://example.com/page4",
    "https://example.com/page5",
]

# Using ThreadPoolExecutor
start = time.time()

with ThreadPoolExecutor(max_workers=5) as executor:
    results = list(executor.map(fetch_url, urls))

elapsed = time.time() - start
print(f"  Fetched {len(urls)} URLs in {elapsed:.2f}s")
for r in results:
    print(f"    {r}")


# --- Example 2: submit() and Future objects ---
print("\n\n--- Example 2: submit() and Future objects ---")
print("  submit() returns a Future — a promise of a future result.")


def calculate_slowly(x):
    """A slow calculation."""
    time.sleep(0.15)
    return x ** 2


start = time.time()

with ThreadPoolExecutor(max_workers=4) as executor:
    # Submit individual tasks
    futures = {}
    for i in range(8):
        future = executor.submit(calculate_slowly, i)
        futures[future] = i

    # Collect results
    print("  Results:")
    for future in as_completed(futures):
        original_input = futures[future]
        result = future.result()
        print(f"    {original_input}^2 = {result}")

elapsed = time.time() - start
print(f"  Total time: {elapsed:.2f}s")
print("  (Note: results arrive in completion order, not input order)")


# --- Example 3: executor.map() for ordered results ---
print("\n\n--- Example 3: executor.map() for ordered results ---")
print("  Unlike as_completed(), map() preserves input order.")


def process_data(item):
    """Process one data item."""
    time.sleep(0.1)
    return item.upper()


items = ["apple", "banana", "cherry", "date", "elderberry"]

start = time.time()
with ThreadPoolExecutor(max_workers=5) as executor:
    results = list(executor.map(process_data, items))
elapsed = time.time() - start

print(f"  Input:  {items}")
print(f"  Output: {results}")
print(f"  Time: {elapsed:.2f}s (vs {0.1 * len(items):.2f}s sequential)")


# --- Example 4: Error handling in futures ---
print("\n\n--- Example 4: Error handling with futures ---")


def risky_task(x):
    """A task that might fail."""
    time.sleep(0.1)
    if x == 3:
        raise ValueError(f"Task {x} failed!")
    return x * 10


with ThreadPoolExecutor(max_workers=4) as executor:
    futures = {
        executor.submit(risky_task, i): i
        for i in range(6)
    }

    for future in as_completed(futures):
        task_id = futures[future]
        try:
            result = future.result()
            print(f"  Task {task_id}: success -> {result}")
        except ValueError as e:
            print(f"  Task {task_id}: FAILED -> {e}")


# --- Example 5: Practical — parallel file processing ---
print("\n\n--- Example 5: Parallel file processing simulation ---")


def process_file(filename):
    """Simulate processing a file (read, transform, save)."""
    time.sleep(0.2)  # Simulate file I/O
    word_count = len(filename) * 100  # Fake word count
    return {
        'file': filename,
        'words': word_count,
        'status': 'processed'
    }


files = [
    "chapter01.txt", "chapter02.txt", "chapter03.txt",
    "chapter04.txt", "chapter05.txt", "chapter06.txt",
    "chapter07.txt", "chapter08.txt",
]

start = time.time()
with ThreadPoolExecutor(max_workers=4) as executor:
    results = list(executor.map(process_file, files))
elapsed = time.time() - start

total_words = sum(r['words'] for r in results)
print(f"  Processed {len(files)} files in {elapsed:.2f}s")
print(f"  Total words: {total_words:,}")
print(
    f"  vs sequential: ~{0.2 * len(files):.2f}s"
)


# =====================================================================
# SECTION 4: MULTIPROCESSING (FOR CPU-BOUND TASKS)
# =====================================================================
"""
========================================================================
  SECTION 4: MULTIPROCESSING (FOR CPU-BOUND TASKS)
========================================================================

  The multiprocessing module creates SEPARATE Python processes,
  each with its own Python interpreter and memory space.

  WHY MULTIPROCESSING?
    The GIL prevents threads from doing CPU work simultaneously.
    Multiprocessing sidesteps this entirely — each process has
    its OWN GIL, its OWN memory, its OWN Python interpreter.

  ANALOGY:
    Threading = one kitchen, multiple cooks sharing one stove
    Multiprocessing = multiple kitchens, each with its own stove

  TRADEOFFS:
    + Truly parallel CPU execution
    + No GIL limitations
    - Higher memory usage (each process copies the interpreter)
    - Data sharing is harder (processes don't share memory)
    - Starting a process is slower than starting a thread

  IMPORTANT FOR macOS/Windows:
    Multiprocessing code that creates processes MUST be inside
    an if __name__ == '__main__': block, or it will cause
    infinite recursion on some platforms.
========================================================================
"""

print("\n\n")
print("=" * 60)
print("SECTION 4: Multiprocessing (CPU-bound)")
print("=" * 60)


# --- Example 1: Why threads don't help with CPU work ---
print("\n--- Example 1: Threads vs Processes for CPU work ---")


def cpu_heavy_work(n):
    """CPU-intensive: check how many primes up to n."""
    count = 0
    for num in range(2, n):
        if all(num % i != 0 for i in range(2, int(num**0.5) + 1)):
            count += 1
    return count


# Sequential (single-threaded)
numbers = [5000, 5000, 5000, 5000]
start = time.time()
results = [cpu_heavy_work(n) for n in numbers]
seq_time = time.time() - start
print(f"  Sequential: found {results} primes")
print(f"  Time: {seq_time:.2f}s")

# Threaded (won't help much due to GIL)
start = time.time()
with ThreadPoolExecutor(max_workers=4) as executor:
    results = list(executor.map(cpu_heavy_work, numbers))
thread_time = time.time() - start
print(f"  Threaded:   found {results} primes")
print(f"  Time: {thread_time:.2f}s (GIL limits parallelism!)")

print()
print("  Notice: threading is NOT faster for CPU work!")
print("  The GIL prevents true parallel CPU execution.")
print("  For CPU-bound tasks, use multiprocessing instead.")


# --- Example 2: Basic multiprocessing.Process ---
print("\n\n--- Example 2: Basic Process creation ---")
print("  Each Process runs in its own Python interpreter.")
print()
print("  Code pattern:")
print("    from multiprocessing import Process")
print("    p = Process(target=my_func, args=(arg1, arg2))")
print("    p.start()")
print("    p.join()")
print()

# NOTE: On macOS, process creation in scripts can be tricky.
# We demonstrate with ProcessPoolExecutor which handles it better.

print("  IMPORTANT: Always wrap process code in:")
print("    if __name__ == '__main__':")
print("  This prevents infinite process spawning on some OS.")


# --- Example 3: ProcessPoolExecutor ---
print("\n\n--- Example 3: ProcessPoolExecutor ---")
print("  The easiest way to use multiprocessing!")


def is_prime(n):
    """Check if a number is prime."""
    if n < 2:
        return False
    if n < 4:
        return True
    if n % 2 == 0 or n % 3 == 0:
        return False
    i = 5
    while i * i <= n:
        if n % i == 0 or n % (i + 2) == 0:
            return False
        i += 6
    return True


def count_primes_in_range(args):
    """Count primes in a range [start, end)."""
    start_num, end_num = args
    count = 0
    for n in range(start_num, end_num):
        if is_prime(n):
            count += 1
    return count


# Split work into chunks
total_range = 100_000
n_chunks = 4
chunk_size = total_range // n_chunks
chunks = [
    (i * chunk_size, (i + 1) * chunk_size)
    for i in range(n_chunks)
]

# Sequential
start = time.time()
seq_results = [count_primes_in_range(c) for c in chunks]
seq_time = time.time() - start
seq_total = sum(seq_results)
print(f"\n  Sequential: {seq_total} primes in 0-{total_range}")
print(f"  Time: {seq_time:.3f}s")

# NOTE: ProcessPoolExecutor may not show speedup in all
# environments (overhead of starting processes). In a real
# application with heavier computation, the speedup is
# significant.
print()
print("  With ProcessPoolExecutor:")
print("    with ProcessPoolExecutor(max_workers=4) as executor:")
print("        results = list(executor.map(func, chunks))")
print()
print("  On a 4-core machine with heavy computation,")
print("  this can be up to 4x faster!")

# We'll demonstrate with a small safe example
try:
    # Use a small example to avoid startup overhead issues
    start = time.time()
    with ProcessPoolExecutor(max_workers=2) as executor:
        results = list(executor.map(
            count_primes_in_range, chunks
        ))
    mp_time = time.time() - start
    mp_total = sum(results)
    print(f"\n  ProcessPool: {mp_total} primes")
    print(f"  Time: {mp_time:.3f}s")
    if mp_time < seq_time:
        print(
            f"  Speedup: {seq_time / mp_time:.1f}x"
        )
    else:
        print("  (Process startup overhead > computation time)")
        print("  Speedup shows with heavier tasks.")
except Exception as e:
    print(f"  ProcessPoolExecutor note: {e}")
    print("  (This is normal in some environments)")


# --- Example 4: Sharing data between processes ---
print("\n\n--- Example 4: Sharing data between processes ---")
print("  Processes do NOT share memory by default.")
print("  Use multiprocessing.Queue, Value, or Array to share.")
print()
print("  1. Queue — for passing messages between processes:")
print("     from multiprocessing import Queue")
print("     q = Queue()")
print("     q.put('hello')     # Producer")
print("     msg = q.get()      # Consumer")
print()
print("  2. Value — for sharing a single value:")
print("     from multiprocessing import Value")
print("     counter = Value('i', 0)  # 'i' = integer, 0 = initial")
print("     counter.value += 1")
print()
print("  3. Array — for sharing an array:")
print("     from multiprocessing import Array")
print("     arr = Array('d', [1.0, 2.0, 3.0])  # 'd' = double")
print()
print("  IMPORTANT: Even with shared memory, use locks to")
print("  prevent race conditions — same problem as with threads!")

# Safe demonstration using Value
print("\n  Demonstration with Value:")
shared_val = Value('i', 0)
print(f"  Initial value: {shared_val.value}")
shared_val.value = 42
print(f"  After setting: {shared_val.value}")


# --- Example 5: multiprocessing.Pool pattern ---
print("\n\n--- Example 5: Pool.map() pattern ---")
print("  Pool is the classic way to do parallel map operations.")
print()
print("  Code pattern:")
print("    from multiprocessing import Pool")
print()
print("    def process(item):")
print("        return item ** 2")
print()
print("    if __name__ == '__main__':")
print("        with Pool(processes=4) as pool:")
print("            results = pool.map(process, range(100))")
print("        print(results)")
print()
print("  Pool.map() is like a parallel version of the built-in")
print("  map() function. It distributes work across processes.")


# =====================================================================
# SECTION 5: WHEN TO USE WHAT
# =====================================================================
"""
========================================================================
  SECTION 5: WHEN TO USE WHAT
========================================================================

  DECISION FLOWCHART:
  ---------------------

  Is your task I/O-bound or CPU-bound?

  I/O-bound (waiting for network, files, databases):
    |
    +--> Do you need many concurrent connections?
    |     |
    |     +--> YES: asyncio (best for 1000+ connections)
    |     +--> NO:  threading or ThreadPoolExecutor
    |
  CPU-bound (heavy computation):
    |
    +--> multiprocessing or ProcessPoolExecutor
    |
  Mixed (some I/O, some CPU):
    |
    +--> Separate I/O threads from CPU processes
         or use ProcessPoolExecutor for everything

  COMPARISON TABLE:
  ------------------
  Feature          | threading      | multiprocessing | asyncio
  -----------------+----------------+-----------------+---------
  Best for         | I/O-bound      | CPU-bound       | I/O-bound
  GIL affected?    | YES            | NO              | N/A
  Memory sharing   | Shared         | Separate        | Shared
  Overhead         | Low            | High            | Very low
  Complexity       | Medium         | Medium          | High
  Max concurrency  | ~100s          | ~CPUs           | ~10,000s
  Data safety      | Need locks     | Need IPC        | Mostly safe
  -----------------+----------------+-----------------+---------

  COMMON PITFALLS:
  -----------------
  1. Using threading for CPU-bound work (GIL makes it useless)
  2. Not using locks with shared data (race conditions)
  3. Creating too many processes (each uses significant memory)
  4. Forgetting if __name__ == '__main__' (infinite spawn)
  5. Trying to share complex objects between processes
  6. Not handling exceptions in worker threads/processes
========================================================================
"""

print("\n\n")
print("=" * 60)
print("SECTION 5: When to Use What")
print("=" * 60)

print("""
  QUICK REFERENCE:

  Task Type         | Solution              | Module
  ------------------+-----------------------+----------------------
  Download files    | ThreadPoolExecutor    | concurrent.futures
  API calls         | ThreadPoolExecutor    | concurrent.futures
  File I/O          | ThreadPoolExecutor    | concurrent.futures
  Database queries  | ThreadPoolExecutor    | concurrent.futures
  Number crunching  | ProcessPoolExecutor   | concurrent.futures
  Image processing  | ProcessPoolExecutor   | concurrent.futures
  Web server        | asyncio               | asyncio
  Chat server       | asyncio               | asyncio

  RULE OF THUMB:
    1. Start with sequential code (simplest)
    2. If too slow and I/O-bound -> ThreadPoolExecutor
    3. If too slow and CPU-bound -> ProcessPoolExecutor
    4. If you need 10,000+ connections -> asyncio
    5. Measure before and after! Don't assume parallel = faster
""")


# =====================================================================
# SECTION 6: PRACTICAL EXAMPLES
# =====================================================================
"""
========================================================================
  SECTION 6: PRACTICAL EXAMPLES
========================================================================

  Real-world patterns combining everything we've learned.
========================================================================
"""

print("=" * 60)
print("SECTION 6: Practical Examples")
print("=" * 60)

# --- Practical 1: Simulated Web Scraper (Threading) ---
print("\n--- Practical 1: Simulated Web Scraper ---")
print("  Scraping multiple 'pages' concurrently with threads.")


def scrape_page(url):
    """Simulate scraping a web page."""
    # Simulate network delay (0.1-0.3s)
    delay = 0.1 + (hash(url) % 20) / 100
    time.sleep(delay)

    # Simulate extracted data
    page_num = url.split('/')[-1]
    return {
        'url': url,
        'title': f'Page {page_num} Title',
        'links': int(page_num) * 3,
        'words': int(page_num) * 150,
    }


urls_to_scrape = [
    f"https://example.com/page/{i}"
    for i in range(1, 11)
]

# Sequential
start = time.time()
seq_results = [scrape_page(url) for url in urls_to_scrape]
seq_time = time.time() - start

# Threaded
start = time.time()
with ThreadPoolExecutor(max_workers=5) as executor:
    threaded_results = list(
        executor.map(scrape_page, urls_to_scrape)
    )
thread_time = time.time() - start

print(f"  Sequential: {seq_time:.2f}s")
print(f"  Threaded:   {thread_time:.2f}s")
print(f"  Speedup:    {seq_time / thread_time:.1f}x")
print(f"  Pages scraped: {len(threaded_results)}")
total_words = sum(r['words'] for r in threaded_results)
print(f"  Total words found: {total_words:,}")


# --- Practical 2: Parallel Prime Number Finder ---
print("\n\n--- Practical 2: Parallel Prime Number Finder ---")
print("  Finding primes in a large range using multiple workers.")


def find_primes_in_range(args):
    """Find all prime numbers in range [start, end)."""
    start_num, end_num = args
    primes = []
    for n in range(max(2, start_num), end_num):
        if is_prime(n):
            primes.append(n)
    return primes


# Split 0-50000 into chunks
total_n = 50_000
num_workers = 4
chunk_sz = total_n // num_workers
work_chunks = [
    (i * chunk_sz, (i + 1) * chunk_sz)
    for i in range(num_workers)
]

# Sequential
start = time.time()
all_primes_seq = []
for chunk in work_chunks:
    all_primes_seq.extend(find_primes_in_range(chunk))
seq_time = time.time() - start

print(f"  Range: 0 to {total_n:,}")
print(f"  Sequential: found {len(all_primes_seq)} primes")
print(f"  Time: {seq_time:.3f}s")

# With threads (to show GIL limitation)
start = time.time()
with ThreadPoolExecutor(max_workers=num_workers) as executor:
    chunk_results = list(
        executor.map(find_primes_in_range, work_chunks)
    )
all_primes_thread = []
for cr in chunk_results:
    all_primes_thread.extend(cr)
thread_time = time.time() - start

print(f"  Threaded:   found {len(all_primes_thread)} primes")
print(f"  Time: {thread_time:.3f}s")

# Show first and last few primes
print(f"  First 5: {all_primes_seq[:5]}")
print(f"  Last 5:  {all_primes_seq[-5:]}")


# --- Practical 3: Progress pattern with threads ---
print("\n\n--- Practical 3: Progress reporting pattern ---")
print("  Track progress of concurrent tasks.")

progress_lock = threading.Lock()
completed_count = 0
total_tasks = 10


def task_with_progress(task_id):
    """A task that reports progress when done."""
    global completed_count
    time.sleep(0.1 + (task_id % 3) * 0.05)

    with progress_lock:
        completed_count += 1
        pct = (completed_count / total_tasks) * 100
        bar_len = 20
        filled = int(bar_len * completed_count / total_tasks)
        bar = '#' * filled + '-' * (bar_len - filled)
        print(
            f"  [{bar}] {pct:5.1f}% "
            f"({completed_count}/{total_tasks}) "
            f"Task {task_id} done"
        )

    return task_id * 2


completed_count = 0
with ThreadPoolExecutor(max_workers=4) as executor:
    futures = [
        executor.submit(task_with_progress, i)
        for i in range(total_tasks)
    ]
    # Wait for all to complete
    results = [f.result() for f in futures]

print(f"  All tasks done! Results: {results}")


# --- Practical 4: Producer-Consumer pattern ---
print("\n\n--- Practical 4: Producer-Consumer pattern ---")
print("  One thread produces data, others consume it.")
print("  This is a VERY common real-world pattern.")

task_queue = queue.Queue(maxsize=20)
results_list = []
results_lock = threading.Lock()


def producer(q, n_items):
    """Produce work items and put them in the queue."""
    for i in range(n_items):
        item = f"item_{i}"
        q.put(item)
        time.sleep(0.02)
    # Signal that production is done
    for _ in range(3):  # One sentinel per consumer
        q.put(None)


def consumer(q, consumer_id):
    """Consume items from the queue and process them."""
    processed = 0
    while True:
        item = q.get()
        if item is None:
            break
        # "Process" the item
        time.sleep(0.03)
        with results_lock:
            results_list.append(
                f"[C{consumer_id}] processed {item}"
            )
        processed += 1
    return processed


start = time.time()

# Start producer
prod = threading.Thread(
    target=producer,
    args=(task_queue, 12)
)
prod.start()

# Start consumers
consumers = []
for cid in range(3):
    c = threading.Thread(
        target=consumer,
        args=(task_queue, cid)
    )
    consumers.append(c)
    c.start()

# Wait for all to finish
prod.join()
for c in consumers:
    c.join()

elapsed = time.time() - start
print(f"  Produced and consumed 12 items in {elapsed:.2f}s")
print(f"  Results ({len(results_list)} processed):")
for r in results_list[:6]:
    print(f"    {r}")
if len(results_list) > 6:
    print(f"    ... and {len(results_list) - 6} more")


# --- Practical 5: Timing decorator for benchmarking ---
print("\n\n--- Practical 5: Benchmarking helper ---")
print("  A decorator to easily compare sequential vs parallel.")


def benchmark(func):
    """Decorator that times function execution."""
    def wrapper(*args, **kwargs):
        start_t = time.time()
        result = func(*args, **kwargs)
        elapsed_t = time.time() - start_t
        print(f"  {func.__name__}: {elapsed_t:.3f}s")
        return result
    return wrapper


@benchmark
def sequential_work(items):
    """Process items sequentially."""
    return [process_data(item) for item in items]


@benchmark
def threaded_work(items):
    """Process items with threads."""
    with ThreadPoolExecutor(max_workers=4) as executor:
        return list(executor.map(process_data, items))


test_items = [f"item_{i}" for i in range(20)]
print("\n  Comparing approaches:")
r1 = sequential_work(test_items)
r2 = threaded_work(test_items)
print(f"  Results match: {r1 == r2}")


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
  Exercise 1: Parallel Downloader
  --------------------------------
  Write a function that simulates downloading N files
  concurrently using ThreadPoolExecutor. Each "download"
  should sleep for a random time (0.1-0.5s). Return the
  total time and compare with sequential.
""")


def parallel_downloader(n_files, max_workers=4):
    """Download n_files concurrently and compare times."""
    def fake_dl(file_id):
        delay = 0.1 + random.random() * 0.4
        time.sleep(delay)
        return f"file_{file_id} ({delay:.2f}s)"

    # Sequential
    start = time.time()
    _ = [fake_dl(i) for i in range(n_files)]
    seq_t = time.time() - start

    # Parallel
    start = time.time()
    with ThreadPoolExecutor(max_workers=max_workers) as ex:
        _ = list(ex.map(fake_dl, range(n_files)))
    par_t = time.time() - start

    return seq_t, par_t


s, p = parallel_downloader(6)
print(f"  Exercise 1: Sequential={s:.2f}s, Parallel={p:.2f}s")
print(f"  Speedup: {s / p:.1f}x")


print("""
  Exercise 2: Thread-Safe Counter Class
  ----------------------------------------
  Create a class SafeCounter with methods:
    - increment()
    - decrement()
    - get_value()
  All methods must be thread-safe using a Lock.
""")


class SafeCounter:
    """A thread-safe counter."""

    def __init__(self, initial=0):
        self._value = initial
        self._lock = threading.Lock()

    def increment(self):
        with self._lock:
            self._value += 1

    def decrement(self):
        with self._lock:
            self._value -= 1

    def get_value(self):
        with self._lock:
            return self._value


# Test
counter = SafeCounter()
threads = []
for _ in range(100):
    t = threading.Thread(target=counter.increment)
    threads.append(t)
    t.start()
for t in threads:
    t.join()
print(f"  Exercise 2: Counter value = {counter.get_value()}")
print(f"  Expected: 100, Correct: {counter.get_value() == 100}")


print("""
  Exercise 3: Parallel Map Function
  ------------------------------------
  Write a function parallel_map(func, items, n_workers=4)
  that works like the built-in map() but runs in parallel
  using ThreadPoolExecutor. Return a list of results.
""")


def parallel_map(func, items, n_workers=4):
    """Apply func to each item in parallel."""
    with ThreadPoolExecutor(max_workers=n_workers) as executor:
        return list(executor.map(func, items))


# Test
def double(x):
    time.sleep(0.05)
    return x * 2


start = time.time()
result = parallel_map(double, range(20), n_workers=5)
elapsed = time.time() - start
print(f"  Exercise 3: {result}")
print(f"  Time: {elapsed:.2f}s (vs ~1.0s sequential)")


print("""
  Exercise 4: Worker Pool with Queue
  -------------------------------------
  Create a system where:
    - A producer puts numbers 1-20 into a queue
    - 3 consumer threads each take numbers and compute
      their factorial
    - Results are collected in a thread-safe list
""")


def factorial(n):
    """Calculate factorial of n."""
    result = 1
    for i in range(2, n + 1):
        result *= i
    return result


def exercise_4():
    """Worker pool with queue for factorial computation."""
    work_q = queue.Queue()
    fact_results = []
    fact_lock = threading.Lock()

    def fact_producer(q):
        for i in range(1, 21):
            q.put(i)
        for _ in range(3):
            q.put(None)

    def fact_consumer(q, cid):
        while True:
            n = q.get()
            if n is None:
                break
            result = factorial(n)
            time.sleep(0.01)
            with fact_lock:
                fact_results.append((n, result))

    prod_t = threading.Thread(target=fact_producer, args=(work_q,))
    prod_t.start()

    cons_threads = []
    for i in range(3):
        ct = threading.Thread(
            target=fact_consumer, args=(work_q, i)
        )
        cons_threads.append(ct)
        ct.start()

    prod_t.join()
    for ct in cons_threads:
        ct.join()

    return sorted(fact_results)


results = exercise_4()
print("  Exercise 4 results (first 5):")
for n, fact in results[:5]:
    print(f"    {n}! = {fact}")
print(f"  Total computed: {len(results)}")


print("""
  Exercise 5: Benchmark Comparison
  -----------------------------------
  Write a function that benchmarks a given function
  running it sequentially, with threads, and reports
  the times and speedup.
""")


def benchmark_comparison(func, items, n_workers=4):
    """Compare sequential vs threaded execution."""
    # Sequential
    start = time.time()
    seq_results = [func(item) for item in items]
    seq_time_val = time.time() - start

    # Threaded
    start = time.time()
    with ThreadPoolExecutor(max_workers=n_workers) as ex:
        thr_results = list(ex.map(func, items))
    thr_time_val = time.time() - start

    return {
        'sequential_time': seq_time_val,
        'threaded_time': thr_time_val,
        'speedup': seq_time_val / max(thr_time_val, 0.001),
        'results_match': seq_results == thr_results,
    }


def slow_square(x):
    time.sleep(0.1)
    return x ** 2


bench = benchmark_comparison(slow_square, range(12))
print("  Exercise 5: Benchmark results:")
print(f"    Sequential: {bench['sequential_time']:.2f}s")
print(f"    Threaded:   {bench['threaded_time']:.2f}s")
print(f"    Speedup:    {bench['speedup']:.1f}x")
print(f"    Results match: {bench['results_match']}")


# =====================================================================
# SUMMARY
# =====================================================================
print("\n\n")
print("=" * 60)
print("LESSON 20 SUMMARY")
print("=" * 60)
print("""
  KEY TAKEAWAYS:

  1. CONCURRENCY vs PARALLELISM
     - Concurrent: tasks overlap in time (one CPU switching)
     - Parallel: tasks run simultaneously (multiple CPUs)
     - The GIL limits Python threads to concurrency, not parallelism

  2. THREADING (I/O-bound tasks)
     - threading.Thread(target=func, args=(...))
     - Use for: network calls, file I/O, database queries
     - Shared memory — MUST use Lock for shared data
     - Race conditions are subtle and dangerous

  3. CONCURRENT.FUTURES (recommended high-level API)
     - ThreadPoolExecutor for I/O-bound tasks
     - ProcessPoolExecutor for CPU-bound tasks
     - executor.map() for ordered results
     - as_completed() for fastest-first results
     - Handles thread/process lifecycle for you

  4. MULTIPROCESSING (CPU-bound tasks)
     - Separate processes, separate GILs
     - True parallel execution on multiple cores
     - Higher memory overhead
     - Use Queue/Value/Array to share data

  5. DECISION GUIDE
     - I/O-bound and < 100 connections -> ThreadPoolExecutor
     - CPU-bound -> ProcessPoolExecutor
     - 1000+ connections -> asyncio (advanced topic)
     - Always measure before and after!

  6. SAFETY
     - Always use Lock when threads share mutable data
     - Use if __name__ == '__main__' with multiprocessing
     - Queue is the safest way to pass data between workers
     - Handle exceptions in worker functions

  CONGRATULATIONS! You now understand Python concurrency.
  Practice with the exercises and always remember:
  MEASURE FIRST, then optimize!
""")
