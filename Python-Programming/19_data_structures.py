"""
17_data_structures.py - Intermediate Data Structures in Python
==============================================================

This module covers essential data structures that every programmer
should know: Stacks, Queues, and Linked Lists. We build each one
from scratch with real-world analogies, runnable examples, and
step-by-step explanations.

Topics covered:
    1. Stacks (LIFO)
    2. Queues (FIFO) and Priority Queues
    3. Linked Lists (Singly and Doubly)
    4. Choosing the Right Data Structure

Author : Learning Python Series
Date   : 2026-03-19
"""

# ============================================================
# IMPORTS
# ============================================================
from collections import deque
import heapq


# ============================================================
# SECTION 1: STACKS (LIFO - Last In, First Out)
# ============================================================
# Real-world analogies:
#   - A stack of plates in a cafeteria: you always take the TOP
#     plate, and new plates go ON TOP.
#   - The browser BACK button: each page you visit is "pushed"
#     onto a stack. Pressing Back "pops" the most recent page.
#   - Undo in a text editor: every action is pushed onto a stack.
#     Ctrl+Z pops the last action and reverses it.
#
# Key rule: the LAST item you put in is the FIRST item you get
# out.  That is why it is called LIFO.
# ============================================================

print("=" * 70)
print("SECTION 1: STACKS (LIFO)")
print("=" * 70)

# ------------------------------------------------------------------
# 1.1  Using a plain Python list as a stack
# ------------------------------------------------------------------
# Python lists already have the two operations we need:
#   list.append(x)  -->  push  (add to the top)
#   list.pop()      -->  pop   (remove from the top)
# Both are O(1) amortized, so lists work great as stacks.

print("\n--- 1.1 Using a list as a stack ---")

stack = []                  # empty stack
stack.append("pancake 1")   # push
stack.append("pancake 2")   # push
stack.append("pancake 3")   # push
print("Stack after pushes:", stack)
# Output: ['pancake 1', 'pancake 2', 'pancake 3']

top = stack.pop()           # pop — removes 'pancake 3'
print("Popped:", top)
print("Stack now:", stack)
# Output: Popped: pancake 3
# Output: Stack now: ['pancake 1', 'pancake 2']

# Peek — look at the top without removing it
if stack:
    print("Top of stack (peek):", stack[-1])

# ------------------------------------------------------------------
# 1.2  Why lists work well as stacks
# ------------------------------------------------------------------
# Internally, Python lists are dynamic arrays.  Adding/removing from
# the END is O(1) amortized because no elements need to shift.
# Adding/removing from the BEGINNING is O(n) because every element
# must shift — so never use insert(0, x) or pop(0) for a stack!

# ------------------------------------------------------------------
# 1.3  Building a Stack class
# ------------------------------------------------------------------
print("\n--- 1.3 Stack class ---")


class Stack:
    """A simple stack (LIFO) built on top of a Python list.

    Think of this like a Pringles can: chips go in from the top
    and come out from the top.  You cannot reach the bottom
    without removing everything above it.
    """

    def __init__(self):
        """Create an empty stack."""
        self._items = []

    def push(self, item):
        """Add an item to the top of the stack.  O(1)."""
        self._items.append(item)

    def pop(self):
        """Remove and return the top item.  O(1).

        Raises IndexError if the stack is empty.
        """
        if self.is_empty():
            raise IndexError("pop from an empty stack")
        return self._items.pop()

    def peek(self):
        """Return the top item WITHOUT removing it.  O(1).

        Raises IndexError if the stack is empty.
        """
        if self.is_empty():
            raise IndexError("peek at an empty stack")
        return self._items[-1]

    def is_empty(self):
        """Return True if the stack has no items."""
        return len(self._items) == 0

    def size(self):
        """Return the number of items in the stack."""
        return len(self._items)

    def __len__(self):
        """Allow len(stack) to work."""
        return len(self._items)

    def __str__(self):
        """Pretty-print: top of stack is on the RIGHT."""
        return "Stack(bottom -> top): " + str(self._items)

    def __repr__(self):
        return f"Stack({self._items!r})"


# Demo
s = Stack()
s.push(10)
s.push(20)
s.push(30)
print(s)                    # Stack(bottom -> top): [10, 20, 30]
print("Peek:", s.peek())    # 30
print("Pop:", s.pop())      # 30
print("Size:", s.size())    # 2
print("Empty?", s.is_empty())  # False
print("len():", len(s))     # 2

# ------------------------------------------------------------------
# 1.4  Practical example: Bracket matching / validation
# ------------------------------------------------------------------
# Problem: given a string of brackets like "({[]})", determine
# whether every opening bracket has a matching closing bracket in
# the correct order.
#
# Algorithm:
#   1. Push every opening bracket onto the stack.
#   2. When you see a closing bracket, pop the stack and check
#      that it matches.
#   3. At the end, the stack should be empty.

print("\n--- 1.4 Bracket matching ---")


def is_balanced(text):
    """Check whether brackets in *text* are properly balanced.

    Supports (), [], and {}.

    >>> is_balanced("({[]})")
    True
    >>> is_balanced("({[}])")
    False
    """
    stack = Stack()
    matching = {')': '(', ']': '[', '}': '{'}
    openers = set(matching.values())

    for ch in text:
        if ch in openers:
            stack.push(ch)
        elif ch in matching:
            if stack.is_empty():
                return False
            if stack.pop() != matching[ch]:
                return False
    return stack.is_empty()


test_cases = [
    ("({[]})", True),
    ("((()))", True),
    ("({[}])", False),    # wrong nesting
    ("((()",   False),    # unclosed
    ("",       True),     # empty is balanced
    ("hello",  True),     # no brackets at all
]

for text, expected in test_cases:
    result = is_balanced(text)
    status = "PASS" if result == expected else "FAIL"
    print(f"  {status}: is_balanced({text!r}) = {result}")

# ------------------------------------------------------------------
# 1.5  Practical example: Reverse a string using a stack
# ------------------------------------------------------------------
print("\n--- 1.5 Reverse a string ---")


def reverse_string(text):
    """Reverse a string by pushing each char, then popping all."""
    stack = Stack()
    for ch in text:
        stack.push(ch)
    result = []
    while not stack.is_empty():
        result.append(stack.pop())
    return "".join(result)


print("Reverse 'hello':", reverse_string("hello"))   # olleh
print("Reverse 'Python':", reverse_string("Python"))  # nohtyP

# ------------------------------------------------------------------
# 1.6  Practical example: Simple undo system
# ------------------------------------------------------------------
print("\n--- 1.6 Simple undo system ---")


class TextEditor:
    """A toy text editor with undo support using a stack.

    Real-world analogy: every keystroke is recorded.  Ctrl+Z pops
    the last action and reverses it.
    """

    def __init__(self):
        self._text = ""
        self._undo_stack = Stack()

    def type_text(self, new_text):
        """Append text and record the action for undo."""
        self._undo_stack.push(("insert", len(new_text)))
        self._text += new_text

    def undo(self):
        """Undo the last action."""
        if self._undo_stack.is_empty():
            print("  Nothing to undo!")
            return
        action, length = self._undo_stack.pop()
        if action == "insert":
            self._text = self._text[:-length]

    def get_text(self):
        return self._text


editor = TextEditor()
editor.type_text("Hello")
editor.type_text(" World")
print("  Text:", editor.get_text())     # Hello World
editor.undo()
print("  After undo:", editor.get_text())  # Hello
editor.undo()
print("  After undo:", editor.get_text())  # (empty)

# ------------------------------------------------------------------
# 1.7  collections.deque as a better stack
# ------------------------------------------------------------------
# deque (double-ended queue) gives O(1) append and pop from BOTH
# ends.  For a pure stack you only need one end, but deque is still
# a great choice because it never needs to reallocate like a list.

print("\n--- 1.7 deque as a stack ---")

dstack = deque()
dstack.append("A")     # push
dstack.append("B")
dstack.append("C")
print("deque stack:", dstack)
print("Pop:", dstack.pop())     # C
print("Pop:", dstack.pop())     # B


# ============================================================
# SECTION 2: QUEUES (FIFO - First In, First Out)
# ============================================================
# Real-world analogies:
#   - A line (queue) at a grocery store: the first person in line
#     is the first person served.
#   - A printer queue: documents are printed in the order they
#     were sent.
#   - Task scheduling in an operating system: processes wait in a
#     queue for CPU time.
#
# Key rule: the FIRST item you put in is the FIRST item you get
# out.  That is why it is called FIFO.
# ============================================================

print("\n" + "=" * 70)
print("SECTION 2: QUEUES (FIFO)")
print("=" * 70)

# ------------------------------------------------------------------
# 2.1  Why lists are BAD for queues
# ------------------------------------------------------------------
# If you use a list as a queue:
#   list.append(x)   -->  enqueue (add to the back)    O(1)  OK
#   list.pop(0)      -->  dequeue (remove from front)  O(n)  BAD!
#
# pop(0) is O(n) because every remaining element must shift one
# position to the left.  For 1 million items, that is 1 million
# shifts on every dequeue!

print("\n--- 2.1 Why lists are bad for queues ---")

bad_queue = [1, 2, 3, 4, 5]
print("Before pop(0):", bad_queue)
removed = bad_queue.pop(0)   # O(n) — everything shifts left!
print("Removed:", removed)
print("After pop(0):", bad_queue)
print("  ^ This works, but pop(0) is O(n). Use deque instead!")

# ------------------------------------------------------------------
# 2.2  collections.deque as a proper queue
# ------------------------------------------------------------------
# deque (pronounced "deck") is a double-ended queue.
#   deque.append(x)    -->  add to the RIGHT end    O(1)
#   deque.popleft()    -->  remove from the LEFT    O(1)
# Both operations are O(1) — perfect for a queue!

print("\n--- 2.2 deque as a queue ---")

q = deque()
q.append("customer A")     # enqueue
q.append("customer B")
q.append("customer C")
print("Queue:", q)

served = q.popleft()        # dequeue — O(1)!
print("Served:", served)    # customer A
print("Queue now:", q)      # customer B, customer C

# ------------------------------------------------------------------
# 2.3  Building a Queue class
# ------------------------------------------------------------------
print("\n--- 2.3 Queue class ---")


class Queue:
    """A FIFO queue built on collections.deque.

    Think of this like a line at a coffee shop: new people join at
    the back, and the person at the front gets served first.
    """

    def __init__(self):
        """Create an empty queue."""
        self._items = deque()

    def enqueue(self, item):
        """Add an item to the BACK of the queue.  O(1)."""
        self._items.append(item)

    def dequeue(self):
        """Remove and return the item at the FRONT.  O(1).

        Raises IndexError if the queue is empty.
        """
        if self.is_empty():
            raise IndexError("dequeue from an empty queue")
        return self._items.popleft()

    def peek(self):
        """Return the front item WITHOUT removing it.  O(1)."""
        if self.is_empty():
            raise IndexError("peek at an empty queue")
        return self._items[0]

    def is_empty(self):
        """Return True if the queue has no items."""
        return len(self._items) == 0

    def size(self):
        """Return the number of items in the queue."""
        return len(self._items)

    def __len__(self):
        return len(self._items)

    def __str__(self):
        items = list(self._items)
        return "Queue(front -> back): " + str(items)

    def __repr__(self):
        return f"Queue({list(self._items)!r})"


# Demo
q = Queue()
q.enqueue("Alice")
q.enqueue("Bob")
q.enqueue("Charlie")
print(q)                        # Queue(front -> back): [...]
print("Front:", q.peek())       # Alice
print("Dequeue:", q.dequeue())  # Alice
print("Dequeue:", q.dequeue())  # Bob
print("Size:", q.size())        # 1

# ------------------------------------------------------------------
# 2.4  Thread-safe queues: queue.Queue (brief mention)
# ------------------------------------------------------------------
# Python's standard library has queue.Queue, which is designed for
# multi-threaded programs.  It uses locks internally so multiple
# threads can safely enqueue and dequeue at the same time.
#
# from queue import Queue as ThreadSafeQueue
# tsq = ThreadSafeQueue(maxsize=10)
# tsq.put("item")
# tsq.get()  # blocks until an item is available
#
# For single-threaded code, collections.deque is simpler and faster.

# ------------------------------------------------------------------
# 2.5  Priority Queue with heapq
# ------------------------------------------------------------------
# A priority queue is like an emergency room: patients are not seen
# in the order they arrive — the most URGENT case goes first.
#
# Python's heapq module implements a MIN-HEAP:
#   - The smallest element is always at the front.
#   - heappush and heappop are O(log n).

print("\n--- 2.5 Priority Queue with heapq ---")

# Example: hospital ER triage
# Lower number = higher priority (1 = critical, 5 = minor)
er_patients = []
heapq.heappush(er_patients, (3, "Bob - broken arm"))
heapq.heappush(er_patients, (1, "Alice - heart attack"))
heapq.heappush(er_patients, (5, "Charlie - paper cut"))
heapq.heappush(er_patients, (2, "Diana - allergic reaction"))

print("ER queue (heap):", er_patients)
print("Next patient:", heapq.heappop(er_patients))  # Alice
print("Next patient:", heapq.heappop(er_patients))  # Diana
print("Next patient:", heapq.heappop(er_patients))  # Bob

# heapq.nlargest and heapq.nsmallest — get the top/bottom N items
numbers = [15, 3, 88, 42, 7, 99, 23, 56]
print("\n3 largest:", heapq.nlargest(3, numbers))    # [99, 88, 56]
print("3 smallest:", heapq.nsmallest(3, numbers))   # [3, 7, 15]

# Using a key function with nlargest/nsmallest
students = [
    {"name": "Alice", "grade": 92},
    {"name": "Bob", "grade": 78},
    {"name": "Charlie", "grade": 95},
    {"name": "Diana", "grade": 88},
]
top2 = heapq.nlargest(2, students, key=lambda s: s["grade"])
print("Top 2 students:", top2)

# ------------------------------------------------------------------
# 2.6  Building a PriorityQueue class
# ------------------------------------------------------------------
print("\n--- 2.6 PriorityQueue class ---")


class PriorityQueue:
    """A priority queue using heapq (min-heap).

    Lower priority number = higher urgency.
    A counter breaks ties so that items with equal priority
    are returned in the order they were added (FIFO tiebreak).
    """

    def __init__(self):
        self._heap = []
        self._counter = 0   # tiebreaker for equal priorities

    def enqueue(self, item, priority=0):
        """Add an item with a given priority.  O(log n)."""
        heapq.heappush(self._heap, (priority, self._counter, item))
        self._counter += 1

    def dequeue(self):
        """Remove and return the highest-priority item.  O(log n)."""
        if self.is_empty():
            raise IndexError("dequeue from empty priority queue")
        priority, _count, item = heapq.heappop(self._heap)
        return item

    def peek(self):
        """Return the highest-priority item without removing it."""
        if self.is_empty():
            raise IndexError("peek at empty priority queue")
        return self._heap[0][2]

    def is_empty(self):
        return len(self._heap) == 0

    def size(self):
        return len(self._heap)

    def __len__(self):
        return len(self._heap)

    def __str__(self):
        items = [(p, item) for p, _c, item in sorted(self._heap)]
        return f"PriorityQueue({items})"


pq = PriorityQueue()
pq.enqueue("low-priority email", priority=5)
pq.enqueue("server is DOWN!", priority=1)
pq.enqueue("meeting reminder", priority=3)
print(pq)
print("Next:", pq.dequeue())  # server is DOWN!
print("Next:", pq.dequeue())  # meeting reminder

# ------------------------------------------------------------------
# 2.7  Practical example: BFS simulation
# ------------------------------------------------------------------
# Breadth-First Search uses a queue to explore a graph level by
# level.  Think of it like ripples in a pond — you explore all
# neighbors before moving to the next layer.

print("\n--- 2.7 BFS simulation ---")

# A simple graph represented as an adjacency dictionary
graph = {
    "A": ["B", "C"],
    "B": ["A", "D", "E"],
    "C": ["A", "F"],
    "D": ["B"],
    "E": ["B", "F"],
    "F": ["C", "E"],
}


def bfs(graph, start):
    """Breadth-First Search: visit all nodes level by level."""
    visited = set()
    queue = Queue()
    queue.enqueue(start)
    visited.add(start)
    order = []

    while not queue.is_empty():
        node = queue.dequeue()
        order.append(node)
        for neighbor in graph[node]:
            if neighbor not in visited:
                visited.add(neighbor)
                queue.enqueue(neighbor)
    return order


print("BFS from A:", bfs(graph, "A"))
# Possible output: ['A', 'B', 'C', 'D', 'E', 'F']

# ------------------------------------------------------------------
# 2.8  Practical example: Hot Potato game
# ------------------------------------------------------------------
# Children stand in a circle passing a "hot potato".  After a fixed
# number of passes the child holding it is eliminated.  Last one
# standing wins.  This is simulated with a queue: dequeue the front
# person and enqueue them at the back (they passed the potato).

print("\n--- 2.8 Hot Potato game ---")


def hot_potato(names, num_passes):
    """Simulate the Hot Potato game.

    After *num_passes* passes, the person holding the potato
    is eliminated.  Returns the winner.
    """
    q = Queue()
    for name in names:
        q.enqueue(name)

    while q.size() > 1:
        # Pass the potato num_passes times
        for _ in range(num_passes):
            # Move front person to the back (they passed it)
            q.enqueue(q.dequeue())
        eliminated = q.dequeue()
        print(f"  Eliminated: {eliminated}")

    return q.dequeue()


players = ["Alice", "Bob", "Charlie", "Diana", "Eve"]
winner = hot_potato(players, 3)
print(f"  Winner: {winner}")

# ------------------------------------------------------------------
# 2.9  Practical example: Task scheduler
# ------------------------------------------------------------------
print("\n--- 2.9 Task scheduler ---")


def task_scheduler(tasks):
    """Process tasks in priority order.

    Each task is a tuple: (priority, description).
    Lower priority number = more urgent.
    """
    pq = PriorityQueue()
    for priority, description in tasks:
        pq.enqueue(description, priority)

    print("  Processing tasks in priority order:")
    step = 1
    while not pq.is_empty():
        task = pq.dequeue()
        print(f"    {step}. {task}")
        step += 1


tasks = [
    (3, "Send weekly report"),
    (1, "Fix production bug"),
    (5, "Update documentation"),
    (2, "Review pull request"),
    (1, "Respond to outage alert"),
]
task_scheduler(tasks)


# ============================================================
# SECTION 3: LINKED LISTS
# ============================================================
# What is a linked list?
#   A linked list is a sequence of NODES.  Each node holds:
#     1. A piece of data (the value).
#     2. A reference (pointer) to the NEXT node.
#
# Real-world analogies:
#   - A treasure hunt: each clue tells you where the NEXT clue is.
#     You cannot jump to clue #5 — you must follow clue #1 -> #2
#     -> #3 -> #4 -> #5.
#   - Train cars linked together: each car is connected to the
#     next one.  To add or remove a car in the middle, you just
#     unlink and relink — no need to shift the other cars.
#
# Why linked lists exist:
#   - Inserting or deleting a node in the middle is O(1) once you
#     have a reference to the node (no shifting needed).
#   - They grow without needing to reallocate a contiguous block.
#
# When Python lists are better:
#   - Random access: list[i] is O(1); linked list is O(n).
#   - Cache locality: list elements are stored together in memory,
#     so the CPU cache can load them efficiently.  Linked list
#     nodes are scattered in memory.
#   - For most Python programs, the built-in list is faster in
#     practice.  Linked lists shine in languages like C/C++ or
#     when you need guaranteed O(1) insertions/deletions.
# ============================================================

print("\n" + "=" * 70)
print("SECTION 3: LINKED LISTS")
print("=" * 70)

# ------------------------------------------------------------------
# 3.1  The Node class
# ------------------------------------------------------------------
# Each node is like a box with two compartments:
#   [data | next ---> ]
# The last node points to None (end of the list).

print("\n--- 3.1 Node class ---")


class Node:
    """A single node in a singly linked list.

    Attributes:
        data: The value stored in this node.
        next_node: Reference to the next Node (or None).
    """

    def __init__(self, data):
        self.data = data
        self.next_node = None   # Points to nothing initially

    def __repr__(self):
        return f"Node({self.data!r})"


# Create some nodes manually to see how linking works
node_a = Node("A")
node_b = Node("B")
node_c = Node("C")

# Link them: A -> B -> C -> None
node_a.next_node = node_b
node_b.next_node = node_c

# Traverse manually
current = node_a
while current is not None:
    print(f"  {current.data}", end="")
    if current.next_node:
        print(" -> ", end="")
    current = current.next_node
print(" -> None")

# ------------------------------------------------------------------
# 3.2  Singly Linked List class
# ------------------------------------------------------------------
# We wrap the nodes in a LinkedList class that provides convenient
# methods: append, prepend, insert_after, delete, search, etc.

print("\n--- 3.2 Singly Linked List ---")


class LinkedList:
    """A singly linked list.

    The list keeps a reference to the HEAD (first node).
    To reach any other node, you traverse from the head.

    Think of it like a chain: you hold one end (the head) and
    follow the links to reach any position.
    """

    def __init__(self):
        """Create an empty linked list."""
        self.head = None
        self._size = 0

    # --- Adding elements ---

    def append(self, data):
        """Add a new node at the END of the list.  O(n).

        We must traverse to the last node to attach the new one.
        (A tail pointer could make this O(1), but we keep it
        simple here.)

        Steps:
            1. Create a new node.
            2. If the list is empty, the new node becomes the head.
            3. Otherwise, walk to the last node and set its
               next_node to the new node.
        """
        new_node = Node(data)
        self._size += 1

        if self.head is None:
            # Empty list — new node is the head
            self.head = new_node
            return

        # Walk to the last node
        current = self.head
        while current.next_node is not None:
            current = current.next_node
        # current is now the last node
        current.next_node = new_node

    def prepend(self, data):
        """Add a new node at the BEGINNING of the list.  O(1).

        Steps:
            1. Create a new node.
            2. Point its next_node to the current head.
            3. Update head to the new node.

        This is O(1) because we never traverse the list!
        """
        new_node = Node(data)
        new_node.next_node = self.head
        self.head = new_node
        self._size += 1

    def insert_after(self, target_data, new_data):
        """Insert a new node AFTER the first node with *target_data*.

        Steps:
            1. Find the node containing target_data.
            2. Create a new node.
            3. Point the new node's next_node to target's next.
            4. Point target's next_node to the new node.

        Returns True if inserted, False if target not found.
        """
        current = self.head
        while current is not None:
            if current.data == target_data:
                new_node = Node(new_data)
                new_node.next_node = current.next_node
                current.next_node = new_node
                self._size += 1
                return True
            current = current.next_node
        return False  # target not found

    # --- Removing elements ---

    def delete(self, data):
        """Delete the FIRST node with the given data.  O(n).

        Steps:
            1. If the head contains the data, update head to
               head.next_node.
            2. Otherwise, walk the list keeping track of the
               PREVIOUS node.  When found, set prev.next_node
               to current.next_node (skip over current).

        Returns True if deleted, False if not found.
        """
        if self.head is None:
            return False

        # Special case: deleting the head
        if self.head.data == data:
            self.head = self.head.next_node
            self._size -= 1
            return True

        # General case: find the node and unlink it
        prev = self.head
        current = self.head.next_node
        while current is not None:
            if current.data == data:
                prev.next_node = current.next_node  # skip current
                self._size -= 1
                return True
            prev = current
            current = current.next_node
        return False

    # --- Searching ---

    def search(self, data):
        """Return True if *data* is in the list, False otherwise."""
        current = self.head
        while current is not None:
            if current.data == data:
                return True
            current = current.next_node
        return False

    # --- Display ---

    def display(self):
        """Print the list in a readable format: A -> B -> C -> None."""
        parts = []
        current = self.head
        while current is not None:
            parts.append(str(current.data))
            current = current.next_node
        parts.append("None")
        return " -> ".join(parts)

    # --- Dunder methods ---

    def __len__(self):
        return self._size

    def __str__(self):
        return self.display()

    def __contains__(self, data):
        """Allow 'x in linked_list' syntax."""
        return self.search(data)

    def __iter__(self):
        """Allow iteration: for item in linked_list."""
        current = self.head
        while current is not None:
            yield current.data
            current = current.next_node


# Demo: build a linked list
ll = LinkedList()
ll.append("Dog")
ll.append("Cat")
ll.append("Fish")
print("After appends:", ll)
# Dog -> Cat -> Fish -> None

ll.prepend("Parrot")
print("After prepend:", ll)
# Parrot -> Dog -> Cat -> Fish -> None

ll.insert_after("Cat", "Hamster")
print("After insert_after Cat:", ll)
# Parrot -> Dog -> Cat -> Hamster -> Fish -> None

ll.delete("Cat")
print("After delete Cat:", ll)
# Parrot -> Dog -> Hamster -> Fish -> None

print("Search 'Dog':", ll.search("Dog"))     # True
print("Search 'Cat':", ll.search("Cat"))     # False
print("Length:", len(ll))                      # 4
print("'Dog' in ll:", "Dog" in ll)            # True

# Iteration
print("Iterating:")
for animal in ll:
    print(f"  - {animal}")

# ------------------------------------------------------------------
# 3.3  Doubly Linked List (concept)
# ------------------------------------------------------------------
# A doubly linked list has nodes with TWO pointers:
#   [prev <--- | data | ---> next]
# This allows traversal in BOTH directions.
#
# Real-world analogy: a music playlist with Previous and Next
# buttons.  You can go forward AND backward.

print("\n--- 3.3 Doubly Linked List (concept) ---")


class DNode:
    """A node for a doubly linked list."""

    def __init__(self, data):
        self.data = data
        self.prev_node = None
        self.next_node = None

    def __repr__(self):
        return f"DNode({self.data!r})"


class DoublyLinkedList:
    """A basic doubly linked list.

    Each node points to both its previous and next neighbors,
    like a chain of paper clips you can follow in either direction.
    """

    def __init__(self):
        self.head = None
        self.tail = None
        self._size = 0

    def append(self, data):
        """Add to the end.  O(1) because we have a tail pointer."""
        new_node = DNode(data)
        self._size += 1
        if self.tail is None:
            self.head = new_node
            self.tail = new_node
        else:
            new_node.prev_node = self.tail
            self.tail.next_node = new_node
            self.tail = new_node

    def prepend(self, data):
        """Add to the beginning.  O(1)."""
        new_node = DNode(data)
        self._size += 1
        if self.head is None:
            self.head = new_node
            self.tail = new_node
        else:
            new_node.next_node = self.head
            self.head.prev_node = new_node
            self.head = new_node

    def display_forward(self):
        """Traverse head -> tail."""
        parts = []
        current = self.head
        while current:
            parts.append(str(current.data))
            current = current.next_node
        return " <-> ".join(parts)

    def display_backward(self):
        """Traverse tail -> head."""
        parts = []
        current = self.tail
        while current:
            parts.append(str(current.data))
            current = current.prev_node
        return " <-> ".join(parts)

    def __len__(self):
        return self._size

    def __str__(self):
        return self.display_forward()


dll = DoublyLinkedList()
dll.append("Song A")
dll.append("Song B")
dll.append("Song C")
dll.prepend("Intro")
print("Forward:", dll.display_forward())
# Intro <-> Song A <-> Song B <-> Song C
print("Backward:", dll.display_backward())
# Song C <-> Song B <-> Song A <-> Intro

# ------------------------------------------------------------------
# 3.4  Practical example: Browser history
# ------------------------------------------------------------------
print("\n--- 3.4 Browser history (using stack) ---")


class BrowserHistory:
    """Simulate browser navigation with Back and Forward.

    Uses two stacks: one for back history, one for forward history.
    This is how real browsers work!
    """

    def __init__(self, homepage):
        self._current = homepage
        self._back_stack = Stack()
        self._forward_stack = Stack()

    def visit(self, url):
        """Visit a new page.  Clears forward history."""
        self._back_stack.push(self._current)
        self._current = url
        self._forward_stack = Stack()  # clear forward

    def back(self):
        """Go back one page."""
        if self._back_stack.is_empty():
            print("    Cannot go back!")
            return self._current
        self._forward_stack.push(self._current)
        self._current = self._back_stack.pop()
        return self._current

    def forward(self):
        """Go forward one page."""
        if self._forward_stack.is_empty():
            print("    Cannot go forward!")
            return self._current
        self._back_stack.push(self._current)
        self._current = self._forward_stack.pop()
        return self._current

    def current_page(self):
        return self._current


browser = BrowserHistory("google.com")
browser.visit("python.org")
browser.visit("github.com")
browser.visit("stackoverflow.com")
print("  Current:", browser.current_page())  # stackoverflow.com
print("  Back:", browser.back())             # github.com
print("  Back:", browser.back())             # python.org
print("  Forward:", browser.forward())       # github.com
browser.visit("docs.python.org")            # clears forward
print("  Visited docs.python.org")
print("  Current:", browser.current_page())  # docs.python.org
browser.forward()                           # Cannot go forward!


# ============================================================
# SECTION 4: CHOOSING THE RIGHT DATA STRUCTURE
# ============================================================
print("\n" + "=" * 70)
print("SECTION 4: CHOOSING THE RIGHT DATA STRUCTURE")
print("=" * 70)

print("""
Comparison Table - Time Complexity (Big O):
+------------------+--------+--------+--------+--------+----------+
| Operation        | list   | deque  | Stack  | Queue  | LinkedL. |
+------------------+--------+--------+--------+--------+----------+
| Access by index  | O(1)   | O(n)   |  N/A   |  N/A   |  O(n)    |
| Append (end)     | O(1)*  | O(1)   | O(1)   | O(1)   |  O(n)**  |
| Prepend (front)  | O(n)   | O(1)   |  N/A   |  N/A   |  O(1)    |
| Insert middle    | O(n)   | O(n)   |  N/A   |  N/A   |  O(1)*** |
| Delete front     | O(n)   | O(1)   |  N/A   | O(1)   |  O(1)    |
| Delete end       | O(1)   | O(1)   | O(1)   |  N/A   |  O(n)    |
| Search           | O(n)   | O(n)   | O(n)   | O(n)   |  O(n)    |
+------------------+--------+--------+--------+--------+----------+
 *  amortized    ** O(1) with tail pointer   *** once you have ref

Decision Guide:
  "I need..."                           -> Use this
  -----------------------------------------------
  Last-in, first-out (LIFO)             -> Stack (list or deque)
  First-in, first-out (FIFO)            -> Queue (deque)
  Priority ordering                     -> PriorityQueue (heapq)
  Fast random access by index           -> list
  Fast insert/delete at both ends       -> deque
  Fast insert/delete in the middle      -> LinkedList
  Thread-safe queue                     -> queue.Queue
  Key-value lookup                      -> dict
  Unique elements                       -> set
""")


# ============================================================
# EXERCISES
# ============================================================
print("=" * 70)
print("EXERCISES")
print("=" * 70)

print("""
Exercise 1: Reverse a List Using a Stack
-----------------------------------------
Write a function reverse_list(lst) that takes a Python list and
returns a new list with elements in reverse order, using a Stack.
Do NOT use lst.reverse() or lst[::-1].

    reverse_list([1, 2, 3, 4, 5])  ->  [5, 4, 3, 2, 1]

Hint: push all elements onto a stack, then pop them off one by one.


Exercise 2: Palindrome Checker with a Queue and a Stack
-------------------------------------------------------
Write a function is_palindrome(text) that returns True if *text*
reads the same forwards and backwards (ignoring case and spaces).
Use a Stack and a Queue: push all characters onto the stack AND
enqueue them.  Then compare: pop from stack and dequeue from queue.
If they always match, it is a palindrome.

    is_palindrome("racecar")       ->  True
    is_palindrome("hello")         ->  False
    is_palindrome("A man a plan")  ->  depends on your cleaning


Exercise 3: Implement a MinStack
---------------------------------
Create a MinStack class that supports push, pop, peek, and also
get_min() — returning the smallest element in the stack — all in
O(1) time.

Hint: maintain a second stack that tracks the current minimum.
When you push a value, also push it onto the min-stack if it is
<= the current minimum.  When you pop, also pop the min-stack if
the popped value equals the current minimum.


Exercise 4: Linked List - Find the Middle Node
-----------------------------------------------
Add a method find_middle() to the LinkedList class that returns
the data of the middle node.  Use the "two-pointer" technique:
  - slow pointer moves 1 step at a time
  - fast pointer moves 2 steps at a time
When fast reaches the end, slow is at the middle.

    1 -> 2 -> 3 -> 4 -> 5 -> None
              ^
         middle = 3


Exercise 5: Implement a Circular Queue
----------------------------------------
Create a CircularQueue class with a fixed maximum size.
When the queue is full and you enqueue a new item, it should
OVERWRITE the oldest item (like a circular buffer or a ring buffer).

Real-world analogy: a security camera that records on a loop —
when the disk is full, the oldest footage is overwritten.

Methods: enqueue, dequeue, peek, is_empty, is_full, size.
""")

print("\nFile 17_data_structures.py executed successfully!")
