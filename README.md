# Python Complete Learning Path

A comprehensive, hands-on Python course covering everything from absolute basics to advanced topics like design patterns, async programming, and memory optimization.

**Every file is runnable** — just execute `python3 <filename>.py` and see the concepts in action with real output.

---

## Repository Structure

```
.
├── Python-Programming/     # 23 files — Core Python (beginner to advanced)
├── Python-OOP/             # 16 files — Object-Oriented Programming
└── README.md
```

---

## Python-Programming (23 Files, 25,000+ Lines)

A complete Python course organized from fundamentals to advanced topics. Each file includes:
- Detailed explanations with real-world analogies
- Multiple runnable examples per concept
- Common mistakes and how to avoid them
- 5 exercises with solutions at the end of each file

### Beginner — Foundations

| # | File | Topics Covered |
|---|------|---------------|
| 01 | `01_intro_to_python.py` | What is Python, installing Python, REPL vs scripts, IDEs (VS Code, PyCharm, Jupyter), syntax rules, PEP 8, reading error messages |
| 02 | `02_data_types_variables.py` | Variables, integers, floats, strings, booleans, `None`, type conversion, `id()`, mutable vs immutable, naming conventions |
| 03 | `03_operators.py` | Arithmetic (`+` `-` `*` `/` `//` `%` `**`), comparison, logical (`and` `or` `not`), bitwise, membership (`in`), identity (`is`), operator precedence |
| 04 | `04_strings.py` | String methods, slicing, f-strings, `.format()`, escape characters, raw strings, string checking methods, regular expressions intro |
| 05 | `05_conditionals.py` | `if`/`elif`/`else`, nested conditionals, ternary expressions, `match`-`case` (Python 3.10+), `pass`, guard clauses, menu-driven programs |
| 06 | `06_loops.py` | `for` loops, `while` loops, `range()`, `enumerate()`, `zip()`, `break`/`continue`/`else`, nested loops, common loop patterns |
| 07 | `07_lists_tuples.py` | Lists (creation, indexing, slicing, methods), tuples (immutability, unpacking, named tuples), list comprehensions, shallow vs deep copy |
| 08 | `08_dictionaries.py` | Dict creation, access (`.get()` vs `[]`), iteration (`.keys()`, `.values()`, `.items()`), nesting, dict comprehensions, `Counter` |
| 09 | `09_sets.py` | Set creation, add/remove, union/intersection/difference/symmetric difference, `frozenset`, performance (O(1) lookup), set comprehensions |
| 10 | `10_functions.py` | Defining functions, parameters, return values, default arguments, scope (LEGB), type hints, docstrings |

### Intermediate — Building Skills

| # | File | Topics Covered |
|---|------|---------------|
| 11 | `11_modules_packages.py` | Import styles, standard library tour, `__name__ == "__main__"`, packages, `pip`, virtual environments (`venv`), `requirements.txt` |
| 12 | `12_comprehensions.py` | List/dict/set comprehensions, generator expressions, nested comprehensions, `if`/`if-else` in comprehensions, walrus operator |
| 13 | `13_advanced_functions.py` | Lambda functions, `*args`/`**kwargs`, decorators (built step-by-step), generators (`yield`), closures, `functools.wraps` |
| 14 | `14_file_handling.py` | Reading/writing files, `with` statement, file modes, `pathlib`, CSV (`csv` module), JSON (`json` module), directory operations |
| 15 | `15_error_handling.py` | `try`/`except`/`else`/`finally`, common exceptions, raising exceptions, custom exceptions, EAFP vs LBYL, `contextlib.suppress` |
| 16 | `16_multidimensional_data.py` | 2D lists, matrices, nested dicts, list-of-dicts, dict-of-lists, 3D structures, choosing the right structure |
| 17 | `17_standard_libraries.py` | `math`, `random`, `statistics`, `datetime`, `os`, `string`, `collections`, `itertools`, `functools`, `json`, `re` — with practical examples |

### Advanced — Professional Level

| # | File | Topics Covered |
|---|------|---------------|
| 18 | `18_regex.py` | `re` module, character classes, quantifiers (greedy vs lazy), groups, lookahead/lookbehind, flags, compiled patterns, practical applications |
| 19 | `19_data_structures.py` | Stacks (LIFO), queues (FIFO), priority queues (`heapq`), linked lists (singly + doubly), `collections.deque`, Big-O comparison |
| 20 | `20_external_libraries.py` | `pip`, `requests` (HTTP/APIs), `numpy` (arrays, vectorization), `pandas` (DataFrames, CSV), pure-Python alternatives for each |
| 21 | `21_threading_multiprocessing.py` | GIL explained, `threading`, `concurrent.futures`, `multiprocessing`, thread safety, locks, CPU-bound vs I/O-bound decision guide |
| 22 | `22_memory_optimization.py` | Reference counting, garbage collection, `sys.getsizeof()`, `__slots__`, generators vs lists, `tracemalloc`, `timeit`, profiling |
| 23 | `23_async_programming.py` | `async`/`await`, `asyncio.run()`, `asyncio.gather()`, event loop, semaphores, async queues, sync vs threading vs async comparison |

---

## Python-OOP (16 Files, 14,500+ Lines)

A dedicated Object-Oriented Programming course, progressing from basic classes to advanced design patterns and software engineering principles.

### Fundamentals — Core OOP Concepts

| # | File | Topics Covered |
|---|------|---------------|
| 01 | `01_classes_and_objects.py` | Classes, objects, `__init__`, `self`, instance vs class attributes, `type()`, `isinstance()` |
| 02 | `02_attributes_and_methods.py` | Instance/class/static methods, `@property` (getters/setters), `__slots__`, dynamic attributes (`getattr`, `setattr`) |
| 03 | `03_encapsulation.py` | Public/protected/private access, name mangling (`__name`), read-only properties, password manager example |
| 04 | `04_inheritance.py` | `super()`, method overriding, multi-level inheritance, multiple inheritance, MRO, diamond problem |
| 05 | `05_polymorphism.py` | Method overriding, duck typing, operator overloading (`__add__`, `__eq__`, etc.), method overloading with `*args` |
| 06 | `06_magic_methods.py` | All dunder methods: representation, comparison, arithmetic, container protocol, context managers, `__call__`, `__hash__` |
| 07 | `07_abstraction.py` | `ABC`, `@abstractmethod`, abstract properties, template method pattern, interfaces via multiple ABCs |
| 08 | `08_composition.py` | Composition vs inheritance, "has-a" vs "is-a", swappable components, strategy pattern, RPG character system |

### Intermediate — Modern Python OOP

| # | File | Topics Covered |
|---|------|---------------|
| 09 | `09_dataclasses_enums.py` | `@dataclass`, `field()`, `__post_init__`, frozen dataclasses, `Enum`, `auto()`, `IntEnum`, `Flag` |
| 10 | `10_mixins_descriptors.py` | Mixin classes (Serializable, Comparable, Observable), descriptor protocol, `__get__`/`__set__`/`__set_name__`, metaclasses |
| 11 | `11_solid_principles.py` | **S**ingle Responsibility, **O**pen/Closed, **L**iskov Substitution, **I**nterface Segregation, **D**ependency Inversion — with full refactoring examples |
| 12 | `12_dry_kiss_yagni.py` | DRY (Don't Repeat Yourself), KISS (Keep It Simple), YAGNI (You Aren't Gonna Need It), Separation of Concerns, Law of Demeter |

### Advanced — Design Patterns

| # | File | Topics Covered |
|---|------|---------------|
| 13 | `13_design_patterns_creational.py` | Factory Method, Abstract Factory, Builder (with method chaining), Singleton (3 implementations), Prototype |
| 14 | `14_design_patterns_structural.py` | Adapter, Decorator Pattern, Facade, Proxy (virtual/protection/logging), Composite, Bridge |
| 15 | `15_design_patterns_behavioral.py` | Observer, Strategy, Command (with undo/redo), State, Iterator, Template Method, Chain of Responsibility |
| 16 | `16_oop_best_practices.py` | Code smells, naming conventions, OOP vs functional vs procedural, unit testing, documentation, **complete Library Management System capstone** |

---

## How to Use This Repository

### Prerequisites
- Python 3.10+ recommended (some files use `match`-`case`)
- No external packages required — everything uses the standard library
- Files using `requests`/`numpy`/`pandas` include pure-Python fallbacks

### Getting Started

```bash
# Clone the repository
git clone <repo-url>
cd python-dersler

# Start from the beginning
python3 Python-Programming/01_intro_to_python.py

# Or jump to any topic
python3 Python-OOP/11_solid_principles.py
```

### Recommended Learning Path

1. **Complete beginner?** Start with `Python-Programming/01` through `10` in order
2. **Know the basics?** Jump to `Python-Programming/11` (modules) or `Python-OOP/01` (classes)
3. **Intermediate?** Try `Python-Programming/18-23` (regex, data structures, threading, async) or `Python-OOP/11-16` (SOLID, design patterns)
4. **Want to practice?** Every file ends with 5 exercises — try solving them before looking at the solutions

### File Format

Each file follows the same consistent structure:

```python
"""
=============================================================
  TOPIC TITLE
=============================================================
Overview of what you'll learn...
"""

# =============================================================
# Section 1 — Concept Name
# =============================================================
# Detailed explanation with real-world analogy...

# Example 1.1
code_here()

# Example 1.2
more_code()

# =============================================================
#  EXERCISES
# =============================================================
"""
EXERCISE 1 — Description
...
"""
```

---

## What Makes This Different

- **Runnable examples** — Every concept has working code you can execute immediately
- **Real-world analogies** — Abstract concepts explained through everyday situations
- **Common mistakes** — Each topic warns about pitfalls beginners actually hit
- **Progressive difficulty** — Files are numbered in learning order
- **No external dependencies** — Works with just Python's standard library
- **Flake8 compliant** — All code follows PEP 8 style guidelines

---

## Contributing

Found a bug or want to improve an explanation? Contributions are welcome!

1. Fork the repository
2. Create a feature branch (`git checkout -b improve-explanation`)
3. Make your changes
4. Run `python3 -m flake8 --max-line-length=100 <file>` to check style
5. Run `python3 <file>` to verify it works
6. Submit a pull request

---

## License

This project is open source and available for educational purposes.
