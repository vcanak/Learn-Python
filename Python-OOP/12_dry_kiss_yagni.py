"""
Software Design Principles: DRY, KISS, YAGNI and More
=====================================================

This module covers fundamental design principles accepted
in professional software development with detailed examples.

These principles are "guidelines" not "rules" — knowing when
to apply them and when to bend them comes with experience.

Contents:
    1. DRY (Don't Repeat Yourself)
    2. KISS (Keep It Simple, Stupid)
    3. YAGNI (You Aren't Gonna Need It)
    4. Separation of Concerns
    5. Law of Demeter
    6. Composition Over Inheritance
    7. Exercises
"""

import math
from abc import ABC, abstractmethod
from functools import wraps
from typing import List, Optional


# ============================================================
# SECTION 1: DRY — Don't Repeat Yourself
# ============================================================

# Real Life Analogy:
# -------------------------
# Imagine you are filling out an official government form.
# You write your name, address and ID number ONCE, and
# every page of the form says "see information on page 1".
#
# If you wrote them separately on each page:
#   - You would write the same info 10 times on 10 pages.
#   - If your address changed, you'd need to update 10 places.
#   - If you forgot one page, there would be inconsistency.
#
# The DRY principle is exactly this: every piece of knowledge,
# every piece of logic, should exist in ONE SINGLE PLACE.

# --- BAD EXAMPLE: Repetitive Code ---

print("=" * 60)
print("SECTION 1: DRY — Don't Repeat Yourself")
print("=" * 60)


def bad_example_repetition():
    """Code written with copy-paste, violating DRY."""

    # Grade calculation for Student 1
    student1_name = "Ali"
    student1_midterm = 70
    student1_final = 85
    student1_avg = student1_midterm * 0.4 + student1_final * 0.6
    if student1_avg >= 50:
        student1_status = "Passed"
    else:
        student1_status = "Failed"
    print(f"{student1_name}: Avg={student1_avg:.1f}, {student1_status}")

    # Grade calculation for Student 2 (SAME LOGIC, COPY-PASTE!)
    student2_name = "Ayse"
    student2_midterm = 45
    student2_final = 50
    student2_avg = student2_midterm * 0.4 + student2_final * 0.6
    if student2_avg >= 50:
        student2_status = "Passed"
    else:
        student2_status = "Failed"
    print(f"{student2_name}: Avg={student2_avg:.1f}, {student2_status}")

    # Grade calculation for Student 3 (AGAIN COPY-PASTE!)
    student3_name = "Mehmet"
    student3_midterm = 90
    student3_final = 95
    student3_avg = student3_midterm * 0.4 + student3_final * 0.6
    if student3_avg >= 50:
        student3_status = "Passed"
    else:
        student3_status = "Failed"
    print(f"{student3_name}: Avg={student3_avg:.1f}, {student3_status}")

    # PROBLEM: If the weight changes from 0.4/0.6 to 0.3/0.7,
    # we need to update 3 DIFFERENT places. What if 100 students?
    # What if the passing grade changes from 50 to 60? Disaster!


print("\n--- BAD: Copy-paste repetition ---")
bad_example_repetition()


# --- GOOD EXAMPLE: DRY applied ---

def calculate_grade(name, midterm, final, midterm_weight=0.4,
                    passing_grade=50):
    """
    Grade calculation with a single function.
    If the weight or passing grade changes, we change it ONLY HERE.
    """
    final_weight = 1 - midterm_weight
    average = midterm * midterm_weight + final * final_weight
    status = "Passed" if average >= passing_grade else "Failed"
    print(f"{name}: Avg={average:.1f}, {status}")
    return average, status


def good_example_dry():
    """Code following the DRY principle, using a function."""
    students = [
        ("Ali", 70, 85),
        ("Ayse", 45, 50),
        ("Mehmet", 90, 95),
    ]
    for name, midterm, final in students:
        calculate_grade(name, midterm, final)


print("\n--- GOOD: DRY applied ---")
good_example_dry()


# --- Repetition Is Not Just Identical Lines! ---
#
# DRY doesn't just mean "don't copy the same code".
# The real point is: the SAME KNOWLEDGE / SAME LOGIC
# should not exist in multiple places.
#
# Example: If tax calculation logic exists both in a function
# and in a class — even if the lines differ, it's a DRY violation.

class BadTaxCalculator:
    """BAD: Tax logic is here."""
    def calculate(self, amount):
        return amount * 0.18  # 18% VAT


def bad_create_invoice(amount):
    """BAD: The same tax logic is ALSO HERE!"""
    tax = amount * 0.18  # Same rate repeated!
    return amount + tax


# GOOD SOLUTION: Single Source of Truth

VAT_RATE = 0.18  # Defined in one single place


class GoodTaxCalculator:
    def calculate(self, amount):
        return amount * VAT_RATE


def good_create_invoice(amount):
    tax = amount * VAT_RATE
    return amount + tax


# --- DRY Techniques ---

# Technique 1: Functions
def calculate_area(radius):
    return math.pi * radius ** 2


# Technique 2: Loops
print("\n--- DRY Technique: Loops ---")
cities = ["Istanbul", "Ankara", "Izmir", "Bursa"]
for city in cities:
    print(f"Welcome, {city}!")


# Technique 3: Shared behavior via inheritance
class Animal:
    def __init__(self, name, sound):
        self._name = name
        self._sound = sound

    def make_sound(self):
        print(f"{self._name}: {self._sound}!")


class Cat(Animal):
    def __init__(self, name):
        super().__init__(name, "Meow")


class Dog(Animal):
    def __init__(self, name):
        super().__init__(name, "Woof woof")


print("\n--- DRY Technique: Inheritance ---")
animals = [Cat("Pamuk"), Dog("Karabas")]
for a in animals:
    a.make_sound()


# Technique 4: Eliminating repetition with decorators
def logging(func):
    """Automatically logs function calls."""
    @wraps(func)
    def wrapper(*args, **kwargs):
        print(f"[LOG] {func.__name__} is being called...")
        result = func(*args, **kwargs)
        print(f"[LOG] {func.__name__} completed.")
        return result
    return wrapper


@logging
def database_query(table):
    print(f"  Fetching data from '{table}' table...")
    return [{"id": 1}, {"id": 2}]


@logging
def read_file(path):
    print(f"  Reading file '{path}'...")
    return "file content"


print("\n--- DRY Technique: Decorator ---")
database_query("users")
read_file("/tmp/config.txt")


# --- WET Anti-Pattern ---
# WET = "Write Everything Twice" or "We Enjoy Typing"
# The exact opposite of DRY. Copy-paste everywhere.

# --- When Does DRY Go Too Far? ---
# "Premature Abstraction"
#
# Don't merge two code blocks just because they LOOK similar.
# Sometimes the similarity is coincidental and they will
# diverge in the future.
#
# Rule: "Abstract on the third repetition" (Rule of Three)


# ============================================================
# SECTION 2: KISS — Keep It Simple, Stupid
# ============================================================

print("\n" + "=" * 60)
print("SECTION 2: KISS — Keep It Simple, Stupid")
print("=" * 60)

# Real Life Analogy:
# -------------------------
# You want to pass through a door.
#
# Solution A: There's a handle, you push it down,
#   the door opens. (KISS)
#
# Solution B: Retina scan + voice recognition + 6-digit
#   password + Bluetooth phone confirmation +
#   fingerprint... (NOT KISS)
#
# Both open the door but one is simple,
# the other is unnecessarily complex.

# --- BAD EXAMPLE: "Clever" but unreadable code ---

print("\n--- BAD: Complex one-liner ---")


def bad_classify(grades):
    """A 'clever' one-liner nobody understands."""
    return [
        (g, 'AA' if g >= 90 else 'BA' if g >= 80 else 'BB'
         if g >= 70 else 'CB' if g >= 60 else 'CC'
         if g >= 50 else 'FF') for g in grades
    ]


grades = [95, 82, 73, 55, 40]
print(bad_classify(grades))


# --- GOOD EXAMPLE: Clear and readable ---

print("\n--- GOOD: Clear and readable ---")


def calculate_letter_grade(numeric_grade):
    """Readable code everyone can understand."""
    if numeric_grade >= 90:
        return "AA"
    elif numeric_grade >= 80:
        return "BA"
    elif numeric_grade >= 70:
        return "BB"
    elif numeric_grade >= 60:
        return "CB"
    elif numeric_grade >= 50:
        return "CC"
    else:
        return "FF"


def good_classify(grades):
    """Calculates the letter grade for each numeric grade."""
    results = []
    for g in grades:
        results.append((g, calculate_letter_grade(g)))
    return results


print(good_classify(grades))


# --- KISS: Complex Comprehension vs Simple Loop ---

print("\n--- KISS: Comprehension vs Loop ---")

# BAD: Nested comprehension
matrix = [[1, 2, 3], [4, 5, 6], [7, 8, 9]]
bad_flat = [
    x for row in matrix for x in row if x % 2 == 0
]
print(f"Complex comprehension: {bad_flat}")

# GOOD: Same result but readable code
good_flat = []
for row in matrix:
    for element in row:
        if element % 2 == 0:
            good_flat.append(element)
print(f"Simple loop:            {good_flat}")

# NOTE: Simple list comprehensions are FINE.
# [x * 2 for x in items]  <-- this is perfectly readable.
# The problem is with multi-layered, filtered, complex ones.


# --- KISS: Function Design ---

# BAD: Giant function that does everything
def bad_report(data, format_type, file_path, email,
               sort, filter_fn, draw_chart, theme):
    """Giant function with 20 parameters and 500 lines."""
    pass  # Imagine...


# GOOD: Small functions each doing one thing
def filter_data(data, criterion):
    """Only does filtering."""
    return [d for d in data if criterion(d)]


def sort_data(data, key):
    """Only does sorting."""
    return sorted(data, key=key)


def format_report(data, format_type="text"):
    """Only does formatting."""
    if format_type == "text":
        return "\n".join(str(d) for d in data)
    return str(data)


# "Code is read 10 times more than it is written."
# — Robert C. Martin


# ============================================================
# SECTION 3: YAGNI — You Aren't Gonna Need It
# ============================================================

print("\n" + "=" * 60)
print("SECTION 3: YAGNI — You Aren't Gonna Need It")
print("=" * 60)

# Real Life Analogy:
# -------------------------
# Building a helicopter pad on your house. "What if I buy
# a helicopter someday?" you say. You never will. But you
# spent money, time and effort on construction. The top
# floor ended up smaller.
#
# YAGNI: If you don't need it now, DON'T BUILD IT.


# --- BAD EXAMPLE: Over-engineering ---

print("\n--- BAD: Over-engineering ---")


class BadCalculator:
    """
    YAGNI violation: For a simple calculator —
    plugin system, logging, database, API support...
    """
    def __init__(self, log_level="DEBUG",
                 db_path=None,
                 plugin_dir=None,
                 api_key=None,
                 theme="dark",
                 language="en",
                 history_limit=1000):
        self._log_level = log_level
        self._db_path = db_path
        self._plugin_dir = plugin_dir
        self._api = api_key
        self._theme = theme
        self._language = language
        self._history = []
        self._history_limit = history_limit
        # ... 50 more lines of configuration ...

    def add(self, a, b):
        # 20 lines of "infrastructure" code for simple addition...
        return a + b


# --- GOOD EXAMPLE: Only What Is Needed ---

print("--- GOOD: Only what is needed ---")


class GoodCalculator:
    """Simple calculator. Period."""
    def add(self, a, b):
        return a + b

    def subtract(self, a, b):
        return a - b

    def multiply(self, a, b):
        return a * b

    def divide(self, a, b):
        if b == 0:
            raise ValueError("Division by zero error!")
        return a / b


calc = GoodCalculator()
print(f"5 + 3 = {calc.add(5, 3)}")
print(f"10 / 3 = {calc.divide(10, 3):.2f}")

# If logging is needed IN THE FUTURE, we add it then.
# If a plugin system is needed IN THE FUTURE, we add it then.
# If it's not needed now, DON'T ADD IT NOW.


# --- Balancing YAGNI with DRY/KISS ---
#
# DRY: "Don't repeat yourself"
# KISS: "Keep it simple"
# YAGNI: "Don't build what you don't need"
#
# The three principles complement each other:
# - Write what's needed now (YAGNI), simply (KISS),
#   without repetition (DRY).


# ============================================================
# SECTION 4: Separation of Concerns
# ============================================================

print("\n" + "=" * 60)
print("SECTION 4: Separation of Concerns")
print("=" * 60)

# Real Life Analogy:
# -------------------------
# In a restaurant, the chef cooks, the waiter serves,
# the cashier handles payments. The chef doesn't also
# wait tables. Everyone FOCUSES ON THEIR OWN JOB.
#
# In code, every module, every class, every function
# should have a SINGLE area of responsibility.

# --- BAD: Everything in one place ---

print("\n--- BAD: Everything in one class ---")


class BadOrder:
    """
    BAD: Data storage, business logic AND presentation
    all in the same class!
    """
    def __init__(self):
        self._products = []

    def add_product(self, name, price):
        self._products.append({"name": name, "price": price})

    def calculate_total(self):
        return sum(p["price"] for p in self._products)

    def save_to_database(self):
        # Data layer code INSIDE BUSINESS LOGIC!
        print("INSERT INTO orders ...")

    def display(self):
        # Presentation code INSIDE BUSINESS LOGIC!
        print("======= ORDER =======")
        for p in self._products:
            print(f"  {p['name']}: {p['price']} TL")
        print(f"  TOTAL: {self.calculate_total()} TL")

    def create_pdf(self):
        # Another presentation form, also here!
        print("Creating PDF...")


bad_order = BadOrder()
bad_order.add_product("Laptop", 25000)
bad_order.add_product("Mouse", 500)
bad_order.display()

# --- GOOD: Layered Architecture (MVC-like) ---

print("\n--- GOOD: Separation of Concerns ---")


# Model: Only data and business logic
class Order:
    """Model layer: Data and business rules."""
    def __init__(self):
        self._products: List[dict] = []

    def add_product(self, name: str, price: float):
        if price < 0:
            raise ValueError("Price cannot be negative!")
        self._products.append({"name": name, "price": price})

    @property
    def products(self):
        return self._products.copy()

    @property
    def total(self):
        return sum(p["price"] for p in self._products)


# Repository (Data Access Layer): Only storage
class OrderRepository:
    """Data access layer: Saving/loading."""
    def save(self, order: Order):
        print(f"[DB] Order saved. Total: {order.total}")

    def load(self, order_id: int) -> Optional[Order]:
        print(f"[DB] Loading order #{order_id}...")
        return None  # Simplified for example


# View (Presentation Layer): Only displaying to user
class OrderView:
    """Presentation layer: Printing to screen."""
    def display(self, order: Order):
        print("======= ORDER =======")
        for p in order.products:
            print(f"  {p['name']}: {p['price']:.2f} TL")
        print(f"  TOTAL: {order.total:.2f} TL")
        print("=======================")


# Usage
order = Order()
order.add_product("Laptop", 25000)
order.add_product("Mouse", 500)

repo = OrderRepository()
repo.save(order)

view = OrderView()
view.display(order)


# ============================================================
# SECTION 5: Law of Demeter
# "Don't Talk to Strangers"
# ============================================================

print("\n" + "=" * 60)
print("SECTION 5: Law of Demeter")
print("=" * 60)

# Real Life Analogy:
# -------------------------
# Imagine a workplace. To ask the manager something:
#
# BAD: You go to the manager's secretary, open the
#      secretary's computer, look at the manager's
#      calendar, and find the meeting room yourself.
#      (manager.secretary.computer.calendar.find_meeting())
#
# GOOD: You ask the manager: "Are you available?"
#       The manager asks their secretary, the secretary
#       checks the calendar. You only talk to the manager.
#       (manager.is_available())

# --- BAD: Chain access ---

print("\n--- BAD: Law of Demeter Violation ---")


class Engine:
    def __init__(self, horsepower):
        self.horsepower = horsepower
        self.temperature = 90

    def start(self):
        print(f"Engine running ({self.horsepower} HP)")


class Car:
    def __init__(self, brand, horsepower):
        self.brand = brand
        self.engine = Engine(horsepower)  # Public access — problematic!


class Garage:
    def __init__(self):
        self.car = Car("Toyota", 150)


# BAD USAGE: Accessing "strangers" through chains
garage = Garage()
# garage -> car -> engine -> temperature (3 LAYERS DEEP!)
print(f"Engine temperature: {garage.car.engine.temperature}")
# This code has to know the internals of garage, car AND engine!


# --- GOOD: Complying with Demeter using wrapper methods ---

print("\n--- GOOD: Law of Demeter Compliant ---")


class GoodEngine:
    def __init__(self, horsepower):
        self._horsepower = horsepower
        self._temperature = 90

    def get_temperature(self):
        return self._temperature


class GoodCar:
    def __init__(self, brand, horsepower):
        self._brand = brand
        self._engine = GoodEngine(horsepower)

    def engine_temperature(self):
        """Wrapper method: Car hides the engine's internals."""
        return self._engine.get_temperature()


class GoodGarage:
    def __init__(self):
        self._car = GoodCar("Toyota", 150)

    def car_engine_temperature(self):
        """Wrapper: Garage only talks to its car."""
        return self._car.engine_temperature()


good_garage = GoodGarage()
print(f"Engine temperature: {good_garage.car_engine_temperature()}")
# Now the garage only knows about ITS OWN car.
# The car only knows about ITS OWN engine.
# Nobody directly accesses "strangers".

# Law of Demeter Summary:
# Inside a method, you can only access:
# 1. Your own class's attributes
# 2. Objects passed as parameters to the method
# 3. Objects created by the method itself
# 4. Components directly owned by the class


# ============================================================
# SECTION 6: Composition Over Inheritance
# ============================================================

print("\n" + "=" * 60)
print("SECTION 6: Composition Over Inheritance")
print("=" * 60)

# We covered this topic in 08_composition.py. Here we
# re-emphasize WHY it matters in the context of principles.

# --- PROBLEM: Design Stuck with Inheritance ---

print("\n--- BAD: Rigid Inheritance Hierarchy ---")


class BadEmployee:
    def work(self):
        print("Working...")

    def receive_salary(self):
        print("Salary received.")


class BadManager(BadEmployee):
    def manage_meeting(self):
        print("Managing meeting...")


class BadIntern(BadEmployee):
    def receive_salary(self):
        # Interns don't get salary but it comes from inheritance!
        raise NotImplementedError("Interns don't receive salary!")


# Problem: Intern inherits from Employee but the receive_salary
# logic doesn't apply to Intern. Inheritance created a wrong
# hierarchy.

# --- GOOD: Flexible Design with Composition ---

print("\n--- GOOD: Flexible Design with Composition ---")


class WorkAbility:
    def work(self):
        print("Working...")


class SalaryAbility:
    def receive_salary(self, amount):
        print(f"Salary received: {amount} TL")


class MeetingManagement:
    def manage_meeting(self):
        print("Managing meeting...")


class Employee:
    """Composition: Combine abilities."""
    def __init__(self, name, abilities=None):
        self.name = name
        self._abilities = abilities or []

    def add_ability(self, ability):
        self._abilities.append(ability)

    def info(self):
        ability_names = [
            type(a).__name__ for a in self._abilities
        ]
        print(f"{self.name}: {', '.join(ability_names)}")


# Manager: works + receives salary + manages meetings
manager = Employee("Ahmet")
manager.add_ability(WorkAbility())
manager.add_ability(SalaryAbility())
manager.add_ability(MeetingManagement())
manager.info()

# Intern: only works (no salary!)
intern = Employee("Zeynep")
intern.add_ability(WorkAbility())
intern.info()


# --- Large Refactoring Example ---

print("\n--- Refactoring: From Inheritance to Composition ---")


# BEFORE: Complex inheritance tree
class OldNotificationSender(ABC):
    @abstractmethod
    def send(self, message):
        pass


class OldEmailSender(OldNotificationSender):
    def send(self, message):
        print(f"[EMAIL] {message}")


class OldSmsSender(OldNotificationSender):
    def send(self, message):
        print(f"[SMS] {message}")


# What if we want to send BOTH email AND sms?
# Multiple inheritance? class EmailAndSms(Email, Sms)? -- MESSY!


# AFTER: With composition
class NotificationChannel(ABC):
    @abstractmethod
    def send(self, message: str):
        pass


class EmailChannel(NotificationChannel):
    def send(self, message):
        print(f"  [EMAIL] {message}")


class SmsChannel(NotificationChannel):
    def send(self, message):
        print(f"  [SMS] {message}")


class PushChannel(NotificationChannel):
    def send(self, message):
        print(f"  [PUSH] {message}")


class NotificationService:
    """Composition: Combine desired channels."""
    def __init__(self):
        self._channels: List[NotificationChannel] = []

    def add_channel(self, channel: NotificationChannel):
        self._channels.append(channel)
        return self  # For method chaining

    def send_notification(self, message: str):
        print(f"Sending notification: '{message}'")
        for channel in self._channels:
            channel.send(message)


service = NotificationService()
service.add_channel(EmailChannel())
service.add_channel(SmsChannel())
service.add_channel(PushChannel())
service.send_notification("Your order has been shipped!")


# ============================================================
# TABLE: Comparison of Principles
# ============================================================

print("\n" + "=" * 60)
print("COMPARISON OF PRINCIPLES")
print("=" * 60)

table = """
+--------+----------------------------+---------------------------+
| Princ. | What To Do?                | What NOT To Do?           |
+--------+----------------------------+---------------------------+
| DRY    | Keep logic in one place    | Copy the same code        |
| KISS   | Write simple and readable  | Unnecessary complexity    |
| YAGNI  | Only build what's needed   | "Maybe we'll need it" code|
| SoC    | Each unit does one job     | Cram everything in one    |
| LoD    | Only talk to neighbors     | a.b.c.d.method() chains   |
| CoI    | Prefer has-a relationships | Deep inheritance trees    |
+--------+----------------------------+---------------------------+
"""
print(table)


# ============================================================
# EXERCISES
# ============================================================

print("=" * 60)
print("EXERCISES")
print("=" * 60)

print("""
EXERCISE 1: DRY Application
----------------------------
Refactor the following code to comply with the DRY principle.
Everything should be written with functions/classes,
no repetition.

    # BAD CODE:
    doctor_name = "Dr. Ayse"
    doctor_salary = 30000
    doctor_tax = doctor_salary * 0.25
    doctor_net = doctor_salary - doctor_tax
    print(f"{doctor_name}: Gross={doctor_salary}, Net={doctor_net}")

    engineer_name = "Eng. Ali"
    engineer_salary = 25000
    engineer_tax = engineer_salary * 0.25
    engineer_net = engineer_salary - engineer_tax
    print(f"{engineer_name}: Gross={engineer_salary}, Net={engineer_net}")

    teacher_name = "Tch. Fatma"
    teacher_salary = 20000
    teacher_tax = teacher_salary * 0.25
    teacher_net = teacher_salary - teacher_tax
    print(f"{teacher_name}: Gross={teacher_salary}, Net={teacher_net}")

EXERCISE 2: KISS Application
-----------------------------
Simplify the following "clever" code to be simple and readable:

    result = (lambda f: f(f))(
        lambda f: lambda n: 1 if n <= 1 else n * f(f)(n-1)
    )(5)  # What is this?!

Hint: This is a factorial calculation. Write a simple function.

EXERCISE 3: YAGNI Application
------------------------------
Write a "Book" class. Requirements:
- The book should have a title, author and page count.
- It should display info with __str__.

THAT'S ALL. Do NOT add database, API, file system, comment
system, rating system. Only what's requested.

EXERCISE 4: Separation of Concerns
------------------------------------
Write a student grading system. There should be 3 separate classes:
- StudentModel: Holds student data (name, grades)
- GradeCalculator: Calculates average, assigns letter grade
- GradeReport: Prints the report to screen

No class should do another class's job.

EXERCISE 5: Law of Demeter
----------------------------
Refactor the following code to comply with the Law of Demeter:

    class CPU:
        def __init__(self):
            self.temperature = 75

    class Motherboard:
        def __init__(self):
            self.cpu = CPU()

    class Computer:
        def __init__(self):
            self.motherboard = Motherboard()

    # BAD: 3 levels deep access
    pc = Computer()
    print(pc.motherboard.cpu.temperature)

Add wrapper methods to each class so that each only
talks to its neighbor.
""")


# ============================================================
# CONCLUSION
# ============================================================

print("=" * 60)
print("MODULE SUMMARY")
print("=" * 60)
print("""
The six principles in this module form the foundation
of professional software:

1. DRY  - Every piece of knowledge in one place.
2. KISS - Simplicity is cleverness.
3. YAGNI - Don't build what you don't need.
4. SoC  - Each unit does one job.
5. LoD  - Only talk to your neighbors.
6. CoI  - Prefer composition over inheritance.

These principles are GUIDELINES, not RULES. They can be
bent depending on the situation. What matters is understanding
the REASONING behind them.
""")
