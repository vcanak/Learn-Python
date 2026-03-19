"""
22_async_programming.py - Asynchronous Programming in Python
=============================================================

This lesson covers asynchronous programming with asyncio — one of
the most powerful features in modern Python. You'll learn how to
write concurrent code that can handle thousands of I/O operations
efficiently using a single thread.

Topics covered:
    1. What is Asynchronous Programming?
    2. Coroutines and async/await
    3. asyncio Basics
    4. Concurrent Execution
    5. Async Iteration
    6. Event Loop
    7. Comparison: sync vs threading vs async
    8. Practical Patterns
    9. Common Pitfalls

Author: Python Learning Series
"""

# ============================================================================
# IMPORTS
# ============================================================================

import asyncio
import time
import random
from concurrent.futures import ThreadPoolExecutor

print("=" * 70)
print("   PYTHON ASYNCHRONOUS PROGRAMMING")
print("=" * 70)


# ============================================================================
# SECTION 1: WHAT IS ASYNCHRONOUS PROGRAMMING?
# ============================================================================

print("\n" + "=" * 70)
print("SECTION 1: WHAT IS ASYNCHRONOUS PROGRAMMING?")
print("=" * 70)

# ---------------------------------------------------------------------------
# Real-World Analogy: Restaurant Kitchen
# ---------------------------------------------------------------------------
#
# SYNCHRONOUS (one cook, one task at a time):
#   Cook starts soup -> waits 20 min for it to boil -> makes salad
#   -> waits 10 min for dressing -> plates dessert
#   Total: very slow! The cook stands idle while waiting.
#
# THREADED (multiple cooks):
#   Cook 1 makes soup, Cook 2 makes salad, Cook 3 makes dessert.
#   Fast, but expensive — you need to pay 3 cooks!
#   Also, they might bump into each other (race conditions).
#
# ASYNCHRONOUS (one smart cook, cooperative multitasking):
#   Cook starts boiling water for soup -> while waiting, chops
#   vegetables for salad -> while dressing marinates, checks on
#   soup -> plates dessert while salad chills.
#   ONE cook, but never standing idle!
#
# This is async programming:
#   - ONE thread (one cook)
#   - While waiting for I/O (boiling, marinating), do other work
#   - Cooperative: each task VOLUNTARILY gives up control (await)
# ---------------------------------------------------------------------------

print("""
Why does async exist?
  - Most programs spend a LOT of time WAITING (network, disk, database)
  - Threads work but are heavyweight and have race conditions
  - Async lets one thread handle thousands of concurrent I/O operations

When to use async:
  - Web servers handling many simultaneous requests
  - Making many API calls concurrently
  - Chat applications, WebSocket servers
  - Any I/O-bound task with many concurrent operations

When NOT to use async:
  - CPU-bound tasks (use multiprocessing instead)
  - Simple scripts that don't need concurrency
  - When your libraries don't support async
""")


# ============================================================================
# SECTION 2: COROUTINES AND async/await
# ============================================================================

print("\n" + "=" * 70)
print("SECTION 2: COROUTINES AND async/await")
print("=" * 70)

# ---------------------------------------------------------------------------
# Analogy: Coroutines = Recipes with "Wait Here" Notes
#
# A normal function is like a recipe you follow straight through.
# A coroutine is like a recipe with sticky notes saying:
#   "Put pasta in water. WAIT HERE (go do something else)."
#   "Check if pasta is done. If not, WAIT HERE."
#   "Drain and serve."
#
# The "await" keyword is the "WAIT HERE" sticky note.
# ---------------------------------------------------------------------------

# --- async def: Defining a Coroutine ---
# 'async def' creates a coroutine function.
# It looks like a regular function but can use 'await'.


async def greet(name):
    """A simple coroutine that greets someone."""
    print(f"  Hello, {name}! Starting greeting...")
    await asyncio.sleep(1)  # Simulate I/O (1 second wait)
    print(f"  Goodbye, {name}! Greeting complete.")
    return f"Greeted {name}"


# IMPORTANT: Calling a coroutine does NOT execute it!
# It returns a coroutine object.
print("\n--- Calling a Coroutine ---")
coro = greet("Alice")
print(f"Type of greet('Alice'): {type(coro)}")
print("The coroutine hasn't run yet! We need asyncio.run().\n")
# Clean up the unawaited coroutine
coro.close()

# To actually RUN a coroutine, use asyncio.run()
print("--- Running a Coroutine with asyncio.run() ---")
result = asyncio.run(greet("Alice"))
print(f"Return value: {result}\n")


# --- You Can Only await Inside async Functions ---
print("--- await Can Only Be Used Inside async Functions ---")
print("This would cause a SyntaxError:")
print("  def regular_function():")
print("      await asyncio.sleep(1)  # ERROR!")
print()
print("This is correct:")
print("  async def async_function():")
print("      await asyncio.sleep(1)  # OK!")


# --- More Examples ---
print("\n--- Example: Async Function with Return Value ---")


async def calculate_slowly(x, y):
    """Simulates a slow calculation (like a database query)."""
    print(f"  Calculating {x} + {y}...")
    await asyncio.sleep(0.5)  # Simulate I/O delay
    result = x + y
    print(f"  Result: {result}")
    return result


result = asyncio.run(calculate_slowly(10, 20))
print(f"  Final result: {result}\n")


# --- Sequential vs Concurrent ---
print("--- Sequential Coroutines (one after another) ---")


async def sequential_example():
    """Run two greetings one after another."""
    start = time.time()
    await greet("Bob")
    await greet("Charlie")
    elapsed = time.time() - start
    print(f"  Sequential took: {elapsed:.1f}s (should be ~2s)")


asyncio.run(sequential_example())


# ============================================================================
# SECTION 3: asyncio BASICS
# ============================================================================

print("\n" + "=" * 70)
print("SECTION 3: asyncio BASICS")
print("=" * 70)

# ---------------------------------------------------------------------------
# Analogy: asyncio = Air Traffic Control
#
# asyncio.run() is like opening the control tower for the day.
# asyncio.sleep() is like a plane being in the air (waiting).
# asyncio.gather() is like clearing multiple planes for takeoff.
# asyncio.create_task() is like scheduling a plane for departure.
# ---------------------------------------------------------------------------

# --- asyncio.run() ---
print("\n--- asyncio.run() — The Entry Point ---")
print("asyncio.run(coroutine) does three things:")
print("  1. Creates a new event loop")
print("  2. Runs the coroutine until it completes")
print("  3. Closes the event loop")
print()


async def simple_demo():
    """Demonstrates basic asyncio usage."""
    print("  Starting simple demo...")
    await asyncio.sleep(0.5)
    print("  Simple demo complete!")
    return 42


value = asyncio.run(simple_demo())
print(f"  Returned: {value}\n")


# --- asyncio.sleep() vs time.sleep() ---
print("--- asyncio.sleep() vs time.sleep() ---")
print("time.sleep(1) BLOCKS the entire thread — nothing else runs!")
print("asyncio.sleep(1) YIELDS control — other tasks can run!\n")


async def async_sleep_demo():
    """Shows that asyncio.sleep doesn't block other tasks."""
    print("  Task A: Starting")
    await asyncio.sleep(1)  # Non-blocking: other tasks can run
    print("  Task A: Done after 1s")


asyncio.run(async_sleep_demo())


# --- asyncio.gather() ---
print("\n--- asyncio.gather() — Run Multiple Coroutines Concurrently ---")


async def download_file(filename, duration):
    """Simulates downloading a file."""
    print(f"  Starting download: {filename}")
    await asyncio.sleep(duration)
    print(f"  Finished download: {filename} ({duration}s)")
    return f"{filename}: {duration}s"


async def download_all_gather():
    """Download multiple files concurrently using gather."""
    start = time.time()

    # gather() runs all coroutines CONCURRENTLY
    results = await asyncio.gather(
        download_file("photo.jpg", 2),
        download_file("video.mp4", 3),
        download_file("document.pdf", 1),
    )

    elapsed = time.time() - start
    print(f"\n  All downloads complete in {elapsed:.1f}s")
    print("  (Should be ~3s, NOT 6s, because they ran concurrently!)")
    print(f"  Results: {results}")


asyncio.run(download_all_gather())


# --- asyncio.create_task() ---
print("\n--- asyncio.create_task() — Schedule a Coroutine ---")


async def background_task(name, duration):
    """A task that runs in the background."""
    print(f"  [{name}] Started")
    await asyncio.sleep(duration)
    print(f"  [{name}] Completed after {duration}s")
    return f"{name} done"


async def create_task_demo():
    """Demonstrates create_task for scheduling."""
    start = time.time()

    # Create tasks — they start running immediately!
    task1 = asyncio.create_task(background_task("Task-A", 2))
    task2 = asyncio.create_task(background_task("Task-B", 1))
    task3 = asyncio.create_task(background_task("Task-C", 3))

    print("  All tasks created! Doing other work...")
    await asyncio.sleep(0.5)
    print("  ...other work done. Now waiting for tasks.\n")

    # Wait for all tasks to complete
    result1 = await task1
    result2 = await task2
    result3 = await task3

    elapsed = time.time() - start
    print(f"\n  Total time: {elapsed:.1f}s")
    print(f"  Results: {result1}, {result2}, {result3}")


asyncio.run(create_task_demo())


# --- Practical: Simulating Multiple File Downloads ---
print("\n--- Practical: Download Simulation ---")


async def download_with_progress(url, size_mb):
    """Simulates downloading with progress updates."""
    print(f"  [{url}] Starting ({size_mb}MB)...")
    chunks = 4
    for i in range(1, chunks + 1):
        await asyncio.sleep(size_mb / chunks * 0.1)
        progress = (i / chunks) * 100
        print(f"  [{url}] {progress:.0f}% complete")
    print(f"  [{url}] DONE!")
    return f"{url}: {size_mb}MB"


async def download_manager():
    """Manages concurrent downloads."""
    files = [
        ("images/cat.jpg", 5),
        ("videos/tutorial.mp4", 20),
        ("docs/manual.pdf", 2),
        ("music/song.mp3", 8),
    ]

    start = time.time()
    tasks = [download_with_progress(url, size) for url, size in files]
    results = await asyncio.gather(*tasks)
    elapsed = time.time() - start

    print(f"\n  All {len(results)} downloads complete!")
    print(f"  Total time: {elapsed:.1f}s")


asyncio.run(download_manager())


# ============================================================================
# SECTION 4: CONCURRENT EXECUTION
# ============================================================================

print("\n" + "=" * 70)
print("SECTION 4: CONCURRENT EXECUTION")
print("=" * 70)

# ---------------------------------------------------------------------------
# Analogy: Concurrent Execution = Juggling
#
# gather() = Throw all balls in the air, catch them all at the end
# wait() = Throw all balls, but you can choose to stop early
# as_completed() = Catch each ball as it comes down
# wait_for() = Throw one ball with a timer — drop it if too slow
# ---------------------------------------------------------------------------

# --- asyncio.gather() — Wait for All ---
print("\n--- asyncio.gather() — Wait for All Results ---")


async def api_call(endpoint, delay):
    """Simulates an API call with variable response time."""
    await asyncio.sleep(delay)
    return {"endpoint": endpoint, "status": 200, "time": delay}


async def gather_demo():
    """Gather all API responses at once."""
    results = await asyncio.gather(
        api_call("/users", 1.0),
        api_call("/posts", 0.5),
        api_call("/comments", 1.5),
    )
    for r in results:
        print(f"  {r['endpoint']}: status={r['status']}, "
              f"time={r['time']}s")


asyncio.run(gather_demo())


# --- asyncio.as_completed() — Process Results as They Arrive ---
print("\n--- asyncio.as_completed() — First Come, First Served ---")


async def fetch_data(source, delay):
    """Simulates fetching data from different sources."""
    await asyncio.sleep(delay)
    return f"Data from {source} (took {delay}s)"


async def as_completed_demo():
    """Process results in the order they complete."""
    tasks = [
        fetch_data("Database", 2.0),
        fetch_data("Cache", 0.3),
        fetch_data("API", 1.0),
        fetch_data("File", 0.5),
    ]

    start = time.time()
    print("  Fetching from all sources concurrently...")

    for coro in asyncio.as_completed(tasks):
        result = await coro
        elapsed = time.time() - start
        print(f"  [{elapsed:.1f}s] {result}")

    print("  All sources fetched!")


asyncio.run(as_completed_demo())


# --- asyncio.wait_for() — Timeout ---
print("\n--- asyncio.wait_for() — With Timeout ---")


async def slow_operation():
    """An operation that takes too long."""
    print("  Slow operation starting...")
    await asyncio.sleep(5)
    return "Completed"


async def timeout_demo():
    """Demonstrates timeout handling."""
    try:
        result = await asyncio.wait_for(
            slow_operation(),
            timeout=2.0
        )
        print(f"  Result: {result}")
    except asyncio.TimeoutError:
        print("  TIMEOUT! Operation took longer than 2 seconds.")
        print("  We can handle this gracefully.")


asyncio.run(timeout_demo())


# --- Practical: Parallel API Calls with Different Response Times ---
print("\n--- Practical: Parallel API Call Simulation ---")


async def simulate_api(name, min_time, max_time):
    """Simulates an API with random response time."""
    delay = random.uniform(min_time, max_time)
    await asyncio.sleep(delay)
    success = random.random() > 0.2  # 80% success rate
    status = 200 if success else 500
    return {
        "api": name,
        "status": status,
        "response_time": round(delay, 2)
    }


async def parallel_api_demo():
    """Make multiple API calls in parallel."""
    apis = [
        ("Users API", 0.5, 2.0),
        ("Products API", 0.3, 1.5),
        ("Orders API", 1.0, 3.0),
        ("Auth API", 0.1, 0.5),
        ("Analytics API", 0.8, 2.5),
    ]

    start = time.time()
    tasks = [simulate_api(name, lo, hi) for name, lo, hi in apis]
    results = await asyncio.gather(*tasks)
    elapsed = time.time() - start

    print(f"  All {len(results)} API calls completed in "
          f"{elapsed:.1f}s:\n")
    for r in results:
        status_icon = "OK" if r["status"] == 200 else "FAIL"
        print(f"  {r['api']:20s} [{status_icon}] "
              f"{r['response_time']}s")


asyncio.run(parallel_api_demo())


# ============================================================================
# SECTION 5: ASYNC ITERATION
# ============================================================================

print("\n" + "=" * 70)
print("SECTION 5: ASYNC ITERATION")
print("=" * 70)

# ---------------------------------------------------------------------------
# Analogy: Async Iteration = Receiving Packages from a Delivery Service
#
# Regular iteration: All packages arrive at once in a big box.
# Async iteration: Packages arrive one by one over time.
#   You process each package as it arrives instead of waiting
#   for all of them.
# ---------------------------------------------------------------------------

# --- async for — Iterating Over Async Iterables ---
print("\n--- async for — Async Iteration ---")


class AsyncCounter:
    """An async iterable that counts with delays."""
    def __init__(self, start, stop):
        self.current = start
        self.stop = stop

    def __aiter__(self):
        return self

    async def __anext__(self):
        if self.current >= self.stop:
            raise StopAsyncIteration
        value = self.current
        self.current += 1
        await asyncio.sleep(0.3)  # Simulate I/O delay
        return value


async def async_for_demo():
    """Demonstrates async for loop."""
    print("  Counting asynchronously:")
    async for number in AsyncCounter(1, 6):
        print(f"  Got number: {number}")
    print("  Done counting!")


asyncio.run(async_for_demo())


# --- async with — Async Context Managers ---
print("\n--- async with — Async Context Managers ---")


class AsyncDatabase:
    """Simulates an async database connection."""
    def __init__(self, name):
        self.name = name

    async def __aenter__(self):
        print(f"  Connecting to {self.name}...")
        await asyncio.sleep(0.5)
        print(f"  Connected to {self.name}!")
        return self

    async def __aexit__(self, exc_type, exc_val, exc_tb):
        print(f"  Disconnecting from {self.name}...")
        await asyncio.sleep(0.3)
        print(f"  Disconnected from {self.name}.")
        return False

    async def query(self, sql):
        """Simulates a database query."""
        await asyncio.sleep(0.2)
        return f"Results for: {sql}"


async def async_with_demo():
    """Demonstrates async context manager."""
    async with AsyncDatabase("PostgreSQL") as db:
        result = await db.query("SELECT * FROM users")
        print(f"  Query result: {result}")
    print("  Database connection properly closed!")


asyncio.run(async_with_demo())


# --- Practical: Async Data Streaming ---
print("\n--- Practical: Async Data Streaming ---")


async def data_stream(source_name, count, delay):
    """Simulates an async data stream (like a WebSocket feed)."""
    for i in range(count):
        await asyncio.sleep(delay)
        data = {
            "source": source_name,
            "value": random.randint(1, 100),
            "seq": i + 1
        }
        yield data


async def process_stream(source_name, count, delay):
    """Process data from an async stream."""
    total = 0
    async for data in data_stream(source_name, count, delay):
        total += data["value"]
        print(f"  [{data['source']}] #{data['seq']}: "
              f"value={data['value']}, running_total={total}")
    print(f"  [{source_name}] Stream complete! Total={total}")
    return total


async def streaming_demo():
    """Run multiple data streams concurrently."""
    start = time.time()
    results = await asyncio.gather(
        process_stream("Sensor-A", 3, 0.4),
        process_stream("Sensor-B", 3, 0.6),
    )
    elapsed = time.time() - start
    print(f"\n  Both streams processed in {elapsed:.1f}s")
    print(f"  Totals: {results}")


asyncio.run(streaming_demo())


# ============================================================================
# SECTION 6: EVENT LOOP
# ============================================================================

print("\n" + "=" * 70)
print("SECTION 6: THE EVENT LOOP")
print("=" * 70)

# ---------------------------------------------------------------------------
# Analogy: Event Loop = A Traffic Controller
#
# Imagine a traffic controller at an intersection:
#   1. Looks at all the cars (tasks) waiting
#   2. Lets one car go (runs a coroutine)
#   3. When that car hits a red light (await), it pauses
#   4. Lets the next car go
#   5. When a red light turns green (I/O completes), the car
#      gets back in the queue
#   6. Repeat forever until all cars have passed
#
# The event loop is this traffic controller:
#   - Maintains a queue of tasks
#   - Runs one task until it hits 'await'
#   - Switches to the next ready task
#   - When an awaited operation completes, the task is resumed
# ---------------------------------------------------------------------------

# HOW THE EVENT LOOP WORKS (diagram in comments):
#
#   +------------------+
#   |    Event Loop     |
#   |                   |
#   |  Task Queue:      |
#   |  [A, B, C]        |
#   |                   |
#   |  1. Run A         |
#   |     -> A awaits   |
#   |     -> Pause A    |
#   |                   |
#   |  2. Run B         |
#   |     -> B awaits   |
#   |     -> Pause B    |
#   |                   |
#   |  3. Run C         |
#   |     -> C awaits   |
#   |     -> Pause C    |
#   |                   |
#   |  4. A's I/O done! |
#   |     -> Resume A   |
#   |     -> A finishes |
#   |                   |
#   |  5. B's I/O done! |
#   |     -> Resume B   |
#   |     ...           |
#   +------------------+

print("""
The Event Loop:
  - asyncio.run() creates an event loop and runs the main coroutine
  - The event loop manages all tasks and switches between them
  - Each 'await' is a point where the loop can switch tasks
  - The loop runs until all tasks complete

Modern Python (3.7+):
  asyncio.run(main())    # Recommended! Handles everything.

Legacy Python (3.6 and earlier):
  loop = asyncio.get_event_loop()
  loop.run_until_complete(main())
  loop.close()

Always prefer asyncio.run() — it's simpler and handles cleanup.
""")


# --- Event Loop in Action ---
print("--- Event Loop in Action ---")


async def task_with_logging(name, steps):
    """A task that logs each step, showing event loop switching."""
    for i in range(1, steps + 1):
        print(f"  {name}: step {i}/{steps}")
        await asyncio.sleep(0.1)  # Yield control to event loop
    print(f"  {name}: COMPLETE")
    return f"{name} finished"


async def event_loop_demo():
    """Watch the event loop switch between tasks."""
    print("  Watch how tasks interleave:\n")
    results = await asyncio.gather(
        task_with_logging("Alpha", 3),
        task_with_logging("Beta", 4),
        task_with_logging("Gamma", 2),
    )
    print(f"\n  Results: {results}")


asyncio.run(event_loop_demo())


# ============================================================================
# SECTION 7: COMPARISON — SYNC vs THREADING vs ASYNC
# ============================================================================

print("\n" + "=" * 70)
print("SECTION 7: SYNC vs THREADING vs ASYNC")
print("=" * 70)

# ---------------------------------------------------------------------------
# We'll do the SAME task three ways and compare:
# Task: "Download" 5 web pages (simulated with sleep)
# ---------------------------------------------------------------------------

PAGES = [
    ("page1.html", 1.0),
    ("page2.html", 0.5),
    ("page3.html", 1.5),
    ("page4.html", 0.8),
    ("page5.html", 1.2),
]
TOTAL_IO_TIME = sum(t for _, t in PAGES)


# --- Approach 1: Sequential (Synchronous) ---
print("\n--- Approach 1: Sequential (Synchronous) ---")


def sync_download(page, delay):
    """Synchronous download simulation."""
    time.sleep(delay)
    return f"Downloaded {page}"


def sync_download_all():
    """Download all pages sequentially."""
    start = time.time()
    results = []
    for page, delay in PAGES:
        result = sync_download(page, delay)
        results.append(result)
    elapsed = time.time() - start
    return results, elapsed


sync_results, sync_time = sync_download_all()
print(f"  Results: {len(sync_results)} pages downloaded")
print(f"  Time: {sync_time:.1f}s (expected ~{TOTAL_IO_TIME}s)")
print("  Each page waits for the previous one to finish.")


# --- Approach 2: Threaded ---
print("\n--- Approach 2: Threaded (concurrent.futures) ---")


def threaded_download_all():
    """Download all pages using threads."""
    start = time.time()
    with ThreadPoolExecutor(max_workers=5) as executor:
        futures = [
            executor.submit(sync_download, page, delay)
            for page, delay in PAGES
        ]
        results = [f.result() for f in futures]
    elapsed = time.time() - start
    return results, elapsed


thread_results, thread_time = threaded_download_all()
max_delay = max(t for _, t in PAGES)
print(f"  Results: {len(thread_results)} pages downloaded")
print(f"  Time: {thread_time:.1f}s (expected ~{max_delay}s)")
print("  All pages download simultaneously in separate threads!")


# --- Approach 3: Async ---
print("\n--- Approach 3: Async (asyncio) ---")


async def async_download(page, delay):
    """Async download simulation."""
    await asyncio.sleep(delay)
    return f"Downloaded {page}"


async def async_download_all():
    """Download all pages using asyncio."""
    start = time.time()
    tasks = [
        async_download(page, delay)
        for page, delay in PAGES
    ]
    results = await asyncio.gather(*tasks)
    elapsed = time.time() - start
    return results, elapsed


async_results, async_time = asyncio.run(async_download_all())
print(f"  Results: {len(async_results)} pages downloaded")
print(f"  Time: {async_time:.1f}s (expected ~{max_delay}s)")
print("  All pages download concurrently in a SINGLE thread!")


# --- Summary ---
print("\n--- Timing Comparison ---")
print(f"  Sequential: {sync_time:.1f}s (one at a time)")
print(f"  Threaded:   {thread_time:.1f}s (parallel, multiple threads)")
print(f"  Async:      {async_time:.1f}s (concurrent, single thread)")
print()
print("  When to use each:")
print("    Sequential: Simple scripts, few operations")
print("    Threaded:   I/O-bound, libraries don't support async")
print("    Async:      I/O-bound, many concurrent operations,")
print("                need high scalability (web servers, etc.)")


# ============================================================================
# SECTION 8: PRACTICAL PATTERNS
# ============================================================================

print("\n" + "=" * 70)
print("SECTION 8: PRACTICAL PATTERNS")
print("=" * 70)

# ---------------------------------------------------------------------------
# Analogy: Design Patterns = Recipes in a Cookbook
#
# These are proven solutions to common async programming challenges.
# ---------------------------------------------------------------------------

# --- Pattern 1: Semaphore — Limiting Concurrency ---
print("\n--- Pattern 1: Semaphore (Rate Limiting) ---")
# A semaphore is like a bouncer at a club:
# only N people (tasks) can be inside at once.


async def limited_download(sem, url, delay):
    """Download with concurrency limit."""
    async with sem:  # Acquire semaphore (wait if at limit)
        print(f"  START: {url}")
        await asyncio.sleep(delay)
        print(f"  DONE:  {url}")
        return f"Downloaded {url}"


async def semaphore_demo():
    """Demonstrates limiting concurrent operations."""
    sem = asyncio.Semaphore(2)  # Max 2 concurrent downloads

    urls = [
        ("file1.zip", 1.0),
        ("file2.zip", 0.8),
        ("file3.zip", 1.2),
        ("file4.zip", 0.5),
        ("file5.zip", 0.7),
    ]

    start = time.time()
    tasks = [
        limited_download(sem, url, delay)
        for url, delay in urls
    ]
    results = await asyncio.gather(*tasks)
    elapsed = time.time() - start

    print(f"\n  {len(results)} downloads complete in {elapsed:.1f}s")
    print("  (Only 2 ran at a time due to semaphore)")


asyncio.run(semaphore_demo())


# --- Pattern 2: Producer-Consumer with asyncio.Queue ---
print("\n--- Pattern 2: Producer-Consumer Queue ---")
# A producer creates items, a consumer processes them.
# Like a factory assembly line:
#   Producer = machine stamping out parts
#   Queue = conveyor belt
#   Consumer = worker assembling parts


async def producer(queue, name, count):
    """Produces items and puts them in the queue."""
    for i in range(count):
        item = f"{name}-item-{i + 1}"
        await asyncio.sleep(random.uniform(0.1, 0.3))
        await queue.put(item)
        print(f"  [Producer {name}] Put: {item}")
    print(f"  [Producer {name}] Done producing.")


async def consumer(queue, name):
    """Consumes items from the queue."""
    items_processed = 0
    while True:
        try:
            item = await asyncio.wait_for(
                queue.get(), timeout=1.0
            )
            await asyncio.sleep(random.uniform(0.2, 0.4))
            print(f"  [Consumer {name}] Processed: {item}")
            queue.task_done()
            items_processed += 1
        except asyncio.TimeoutError:
            print(f"  [Consumer {name}] No more items. "
                  f"Processed {items_processed} total.")
            break


async def producer_consumer_demo():
    """Demonstrates the producer-consumer pattern."""
    queue = asyncio.Queue(maxsize=5)  # Buffer of 5 items

    # Start producers and consumers concurrently
    await asyncio.gather(
        producer(queue, "A", 3),
        producer(queue, "B", 3),
        consumer(queue, "Worker-1"),
        consumer(queue, "Worker-2"),
    )


asyncio.run(producer_consumer_demo())


# --- Pattern 3: Retry with Exponential Backoff ---
print("\n--- Pattern 3: Retry with Exponential Backoff ---")
# When a network request fails, retry with increasing delays:
# 1st retry: wait 1s, 2nd: wait 2s, 3rd: wait 4s, etc.
# This prevents overwhelming a struggling server.

call_count = 0


async def flaky_api():
    """Simulates an unreliable API (fails first 2 times)."""
    global call_count
    call_count += 1
    if call_count <= 2:
        raise ConnectionError(
            f"API call #{call_count} failed!"
        )
    return {"data": "success", "attempt": call_count}


async def retry_with_backoff(
    coro_func, max_retries=5, base_delay=0.5
):
    """Retries a coroutine with exponential backoff."""
    for attempt in range(1, max_retries + 1):
        try:
            result = await coro_func()
            print(f"  Attempt {attempt}: SUCCESS!")
            return result
        except Exception as e:
            if attempt == max_retries:
                print(f"  Attempt {attempt}: FAILED (no more retries)")
                raise
            delay = base_delay * (2 ** (attempt - 1))
            print(f"  Attempt {attempt}: FAILED ({e})")
            print(f"  Retrying in {delay}s...")
            await asyncio.sleep(delay)

    return None


async def retry_demo():
    """Demonstrates retry with exponential backoff."""
    global call_count
    call_count = 0

    try:
        result = await retry_with_backoff(flaky_api)
        print(f"  Final result: {result}")
    except ConnectionError:
        print("  All retries exhausted!")


asyncio.run(retry_demo())


# --- Pattern 4: Graceful Shutdown ---
print("\n--- Pattern 4: Graceful Shutdown ---")


async def long_running_task(name, duration):
    """A task that does periodic work."""
    try:
        for i in range(int(duration * 10)):
            await asyncio.sleep(0.1)
            if i % 5 == 0:
                print(f"  [{name}] Working... ({i / 10:.1f}s)")
    except asyncio.CancelledError:
        print(f"  [{name}] Received cancel — cleaning up...")
        await asyncio.sleep(0.1)  # Simulate cleanup
        print(f"  [{name}] Cleanup done. Goodbye!")
        raise  # Re-raise to acknowledge cancellation


async def graceful_shutdown_demo():
    """Demonstrates cancelling tasks gracefully."""
    task1 = asyncio.create_task(long_running_task("Worker-1", 5))
    task2 = asyncio.create_task(long_running_task("Worker-2", 5))

    # Let tasks run for 1 second
    await asyncio.sleep(1)

    # Cancel all tasks
    print("\n  >>> Initiating graceful shutdown <<<\n")
    task1.cancel()
    task2.cancel()

    # Wait for cancellation to complete
    for task in [task1, task2]:
        try:
            await task
        except asyncio.CancelledError:
            pass

    print("\n  All tasks shut down gracefully!")


asyncio.run(graceful_shutdown_demo())


# ============================================================================
# SECTION 9: COMMON PITFALLS
# ============================================================================

print("\n" + "=" * 70)
print("SECTION 9: COMMON PITFALLS")
print("=" * 70)

# ---------------------------------------------------------------------------
# Analogy: Pitfalls = Potholes on the Async Road
#
# These mistakes are VERY common, even among experienced developers.
# Knowing them will save you hours of debugging.
# ---------------------------------------------------------------------------

# --- Pitfall 1: Forgetting to await ---
print("\n--- Pitfall 1: Forgetting to await a Coroutine ---")


async def compute():
    """A coroutine that returns a value."""
    await asyncio.sleep(0.1)
    return 42


async def pitfall_1_demo():
    """Shows what happens when you forget await."""
    # WRONG: Missing await — gets a coroutine object, not the result!
    result_wrong = compute()  # Returns coroutine, NOT 42
    print(f"  Without await: {result_wrong}")
    print(f"  Type: {type(result_wrong)}")
    # Clean up
    result_wrong.close()

    # RIGHT: With await — gets the actual result
    result_right = await compute()
    print(f"  With await: {result_right}")
    print(f"  Type: {type(result_right)}")


asyncio.run(pitfall_1_demo())


# --- Pitfall 2: Using time.sleep() in async code ---
print("\n--- Pitfall 2: time.sleep() vs asyncio.sleep() ---")


async def blocking_sleep_demo():
    """Shows the problem with time.sleep in async code."""
    async def task_a():
        print("  Task A: start")
        await asyncio.sleep(1)  # Non-blocking — correct!
        print("  Task A: end")

    async def task_b_blocking():
        print("  Task B: start")
        time.sleep(1)  # BLOCKING — freezes everything!
        print("  Task B: end (BLOCKED the event loop!)")

    async def task_b_correct():
        print("  Task B: start")
        await asyncio.sleep(1)  # Non-blocking — correct!
        print("  Task B: end")

    print("  BAD: time.sleep blocks the event loop:")
    start = time.time()
    await asyncio.gather(task_a(), task_b_blocking())
    elapsed = time.time() - start
    print(f"  Time: {elapsed:.1f}s (should be 1s, but ~2s!)\n")

    print("  GOOD: asyncio.sleep yields control:")
    start = time.time()
    await asyncio.gather(task_a(), task_b_correct())
    elapsed = time.time() - start
    print(f"  Time: {elapsed:.1f}s (concurrent — ~1s!)")


asyncio.run(blocking_sleep_demo())


# --- Pitfall 3: Calling async from sync ---
print("\n--- Pitfall 3: Calling Async from Sync Code ---")
print("  You CANNOT use 'await' in regular (sync) functions.")
print("  Solution: use asyncio.run() as the bridge.\n")
print("  BAD:")
print("    def main():")
print("        result = await some_coroutine()  # SyntaxError!")
print()
print("  GOOD:")
print("    def main():")
print("        result = asyncio.run(some_coroutine())  # Works!")


# --- Pitfall 4: CPU-bound Work in Async ---
print("\n--- Pitfall 4: CPU-bound Work Blocks the Event Loop ---")


async def cpu_bound_demo():
    """Shows that CPU work blocks the event loop."""

    def heavy_computation():
        """CPU-intensive work (no await points)."""
        total = 0
        for i in range(2_000_000):
            total += i * i
        return total

    async def timer():
        """A task that should tick every 0.5s."""
        for i in range(3):
            print(f"  Timer tick {i + 1}")
            await asyncio.sleep(0.5)

    print("  CPU-bound work blocks other tasks:")
    start = time.time()
    task = asyncio.create_task(timer())

    # This blocks the event loop — timer can't tick!
    result = heavy_computation()
    print(f"  Heavy computation done: {result}")

    await task
    elapsed = time.time() - start
    print(f"  Total time: {elapsed:.1f}s")
    print("  Notice: timer ticks are delayed!\n")

    print("  Fix: Use run_in_executor for CPU-bound work:")

    async def better_approach():
        loop = asyncio.get_running_loop()
        task_t = asyncio.create_task(timer())

        # Run CPU work in a thread pool — doesn't block!
        result_val = await loop.run_in_executor(
            None, heavy_computation
        )
        print(f"  Heavy computation done: {result_val}")
        await task_t

    start = time.time()
    await better_approach()
    elapsed = time.time() - start
    print(f"  Total time: {elapsed:.1f}s")
    print("  Timer ticks are no longer delayed!")


asyncio.run(cpu_bound_demo())


# ============================================================================
# EXERCISES
# ============================================================================

print("\n" + "=" * 70)
print("EXERCISES")
print("=" * 70)

print("""
Exercise 1: Async Timer
------------------------
Write an async function called 'countdown(name, seconds)' that
prints a countdown from 'seconds' to 0, waiting 1 second between
each number. Then run THREE countdowns concurrently:
  countdown("Timer-A", 5)
  countdown("Timer-B", 3)
  countdown("Timer-C", 7)

The total time should be ~7 seconds (not 15!).


Exercise 2: Async Web Scraper Simulation
-----------------------------------------
Create an async function 'fetch_page(url)' that:
  - Simulates a random response time (0.5 to 3.0 seconds)
  - Returns a dict with the url, status code (200 or 404 randomly),
    and response time

Write a main function that fetches 10 URLs concurrently and prints
results as they complete (use as_completed).


Exercise 3: Rate-Limited Downloader
-------------------------------------
Write an async downloader that downloads 20 files concurrently
but limits to only 3 simultaneous downloads using a Semaphore.
Each download takes a random time between 0.5 and 2.0 seconds.
Print when each download starts and finishes, and show the total time.


Exercise 4: Async Chat Room Simulation
----------------------------------------
Create a producer-consumer system that simulates a chat room:
  - 3 "users" (producers) send messages at random intervals
  - 2 "display workers" (consumers) process and print messages
  - Use asyncio.Queue
  - Each user sends 3 messages, then stops
  - Workers stop when the queue is empty for 2 seconds


Exercise 5: Timeout Handler
-----------------------------
Write a function 'fetch_with_fallback(primary_url, fallback_url)'
that:
  - Tries to fetch the primary URL (simulated with random delay)
  - If it takes more than 2 seconds, cancels it and tries the fallback
  - The fallback always responds in 0.5 seconds
  - Returns whichever result was obtained

Test it multiple times to see both outcomes.
""")


# ============================================================================
# EXERCISE SOLUTIONS
# ============================================================================

print("=" * 70)
print("EXERCISE SOLUTIONS")
print("=" * 70)

# --- Exercise 1 Solution ---
print("\n--- Exercise 1 Solution: Async Timer ---")


async def countdown(name, seconds):
    """Counts down from seconds to 0."""
    for i in range(seconds, -1, -1):
        print(f"  [{name}] {i}")
        if i > 0:
            await asyncio.sleep(1)
    print(f"  [{name}] DONE!")


async def exercise_1():
    start = time.time()
    await asyncio.gather(
        countdown("Timer-A", 3),
        countdown("Timer-B", 2),
        countdown("Timer-C", 4),
    )
    elapsed = time.time() - start
    print(f"  Total time: {elapsed:.1f}s (concurrent!)")


# Using shorter times for demo purposes
asyncio.run(exercise_1())


# --- Exercise 2 Solution ---
print("\n--- Exercise 2 Solution: Async Web Scraper ---")


async def fetch_page(url):
    """Simulates fetching a web page."""
    delay = random.uniform(0.3, 1.5)
    await asyncio.sleep(delay)
    status = random.choice([200, 200, 200, 200, 404])
    return {
        "url": url,
        "status": status,
        "time": round(delay, 2)
    }


async def exercise_2():
    urls = [f"https://example.com/page{i}" for i in range(1, 8)]
    start = time.time()

    tasks = [fetch_page(url) for url in urls]
    for coro in asyncio.as_completed(tasks):
        result = await coro
        elapsed = time.time() - start
        status = "OK" if result["status"] == 200 else "NOT FOUND"
        print(f"  [{elapsed:.1f}s] {result['url']} -> "
              f"{status} ({result['time']}s)")

    total = time.time() - start
    print(f"  All done in {total:.1f}s!")


asyncio.run(exercise_2())


# --- Exercise 3 Solution ---
print("\n--- Exercise 3 Solution: Rate-Limited Downloader ---")


async def rate_limited_download(sem, file_id):
    """Downloads a file with rate limiting."""
    async with sem:
        delay = random.uniform(0.3, 1.0)
        print(f"  START file_{file_id:02d} "
              f"(will take {delay:.1f}s)")
        await asyncio.sleep(delay)
        print(f"  DONE  file_{file_id:02d}")
        return file_id


async def exercise_3():
    sem = asyncio.Semaphore(3)  # Max 3 concurrent
    start = time.time()
    tasks = [
        rate_limited_download(sem, i)
        for i in range(1, 11)  # 10 files for demo
    ]
    results = await asyncio.gather(*tasks)
    elapsed = time.time() - start
    print(f"\n  Downloaded {len(results)} files in {elapsed:.1f}s")
    print("  (Only 3 at a time due to semaphore)")


asyncio.run(exercise_3())


# --- Exercise 4 Solution ---
print("\n--- Exercise 4 Solution: Chat Room ---")


async def chat_user(queue, username, msg_count):
    """Simulates a chat user sending messages."""
    messages = [
        "Hello everyone!",
        "How are you?",
        "Great discussion!",
        "Goodbye!",
        "See you later!",
    ]
    for i in range(msg_count):
        await asyncio.sleep(random.uniform(0.1, 0.5))
        msg = random.choice(messages)
        await queue.put(f"[{username}]: {msg}")
        print(f"  {username} sent: {msg}")


async def chat_display(queue, worker_name):
    """Displays chat messages."""
    count = 0
    while True:
        try:
            msg = await asyncio.wait_for(
                queue.get(), timeout=1.0
            )
            print(f"  {worker_name} displays -> {msg}")
            queue.task_done()
            count += 1
        except asyncio.TimeoutError:
            print(f"  {worker_name} stopping "
                  f"({count} messages displayed)")
            break


async def exercise_4():
    queue = asyncio.Queue()
    await asyncio.gather(
        chat_user(queue, "Alice", 2),
        chat_user(queue, "Bob", 2),
        chat_user(queue, "Charlie", 2),
        chat_display(queue, "Display-1"),
        chat_display(queue, "Display-2"),
    )


asyncio.run(exercise_4())


# --- Exercise 5 Solution ---
print("\n--- Exercise 5 Solution: Timeout Handler ---")


async def fetch_url(url, min_delay, max_delay):
    """Simulates fetching a URL with random delay."""
    delay = random.uniform(min_delay, max_delay)
    await asyncio.sleep(delay)
    return f"Response from {url} ({delay:.1f}s)"


async def fetch_with_fallback(primary_url, fallback_url):
    """Tries primary, falls back on timeout."""
    try:
        result = await asyncio.wait_for(
            fetch_url(primary_url, 0.5, 3.0),
            timeout=1.5
        )
        print(f"  Primary succeeded: {result}")
        return result
    except asyncio.TimeoutError:
        print("  Primary timed out! Trying fallback...")
        result = await fetch_url(fallback_url, 0.3, 0.5)
        print(f"  Fallback succeeded: {result}")
        return result


async def exercise_5():
    for i in range(4):
        print(f"\n  Attempt {i + 1}:")
        result = await fetch_with_fallback(
            "https://slow-api.com/data",
            "https://fast-backup.com/data"
        )
        print(f"  Final result: {result}")


asyncio.run(exercise_5())

print("\n" + "=" * 70)
print("END OF LESSON 22: ASYNCHRONOUS PROGRAMMING")
print("=" * 70)
