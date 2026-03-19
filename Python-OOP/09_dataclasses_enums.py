"""
=============================================================
  TOPIC 9 — DATACLASSES & ENUMS
=============================================================
Covers:
  1. Dataclasses  -- less boilerplate for data-holding classes
     - Basics: auto-generated __init__, __repr__, __eq__
     - Ordering and frozen (immutable) dataclasses
     - field() for mutable defaults and metadata
     - __post_init__ for post-creation logic
     - Dataclass inheritance
  2. Enums        -- fixed sets of named constants
     - Basic Enum, auto(), string enums
     - Enum methods and properties
     - IntEnum for integer-compatible enums
     - Flag enum for combinable options

WHY DATACLASSES?
  Imagine you have a class that mostly holds data -- a Point, a
  Student record, a configuration object.  Without dataclasses,
  you'd write __init__, __repr__, __eq__ by hand EVERY TIME.
  That's tedious and error-prone.  Dataclasses automate all of
  that with a single decorator: @dataclass.

WHY ENUMS?
  Imagine you use strings like "active", "pending", "deleted"
  everywhere in your code.  One typo ("actve") and you have a
  silent bug.  Enums give you fixed, named constants that your
  IDE can auto-complete and Python can validate.
"""

from dataclasses import dataclass, field, fields, asdict, astuple
from enum import Enum, auto, IntEnum, Flag, unique
import json


# =============================================================
# 1 - Dataclasses (Python 3.7+)
# =============================================================
# Writing __init__, __repr__, __eq__ for every class is tedious.
# Dataclasses automate this!
#
# HOW IT WORKS:
#   1. Add @dataclass decorator above the class.
#   2. Define attributes with type annotations (name: type).
#   3. Python auto-generates __init__, __repr__, and __eq__.
#
# You can still add your own methods -- dataclasses are normal
# classes with less boilerplate.


# -------------------------------------------------------------
# 1.1 - Basic Dataclass
# -------------------------------------------------------------
# REAL-WORLD ANALOGY:
#   Think of a dataclass like a form template.  You define the
#   fields once (name, age, email), and Python automatically
#   knows how to create the form, print it, and compare two
#   filled-out forms for equality.

@dataclass
class Point:
    """With @dataclass, Python auto-generates:
      __init__(self, x, y)
      __repr__  -> "Point(x=3, y=4)"
      __eq__    -> compares x and y values
    We didn't write any of that!
    """
    x: float
    y: float

    def distance_to(self, other):
        """Custom methods work normally in dataclasses."""
        return ((self.x - other.x)**2 + (self.y - other.y)**2) ** 0.5


p1 = Point(3, 4)
p2 = Point(0, 0)

print(f"p1 = {p1}")                                # Point(x=3, y=4)
print(f"p1 == Point(3, 4): {p1 == Point(3, 4)}")   # True
print(f"Distance: {p1.distance_to(p2):.2f}")        # 5.00


# WITHOUT dataclass, you'd have to write all of this:
#
# class PointManual:
#     def __init__(self, x, y):
#         self.x = x
#         self.y = y
#     def __repr__(self):
#         return f"PointManual(x={self.x}, y={self.y})"
#     def __eq__(self, other):
#         return self.x == other.x and self.y == other.y
#
# That's 8 lines just for basic functionality!  Dataclass does
# it in 3 lines (the decorator + 2 field definitions).


# -------------------------------------------------------------
# 1.2 - Ordering and Frozen (Immutable) Dataclasses
# -------------------------------------------------------------
# order=True:   auto-generates __lt__, __le__, __gt__, __ge__
#               so you can sort instances.  Comparison uses the
#               field order: first field is most significant.
# frozen=True:  makes the object immutable (can't change attrs).
#               This also makes the object hashable, so you can
#               use it as a dict key or put it in a set.

@dataclass(order=True, frozen=True)
class Student:
    """Sorted by GPA (first field determines sort order).
    frozen=True means you can't modify any attribute after creation.

    WHY frozen?
      - Thread safety: immutable objects can't be corrupted
      - Hashability: you can use frozen dataclasses as dict keys
      - Clarity: signals that this data shouldn't change
    """
    gpa: float
    name: str = ""
    student_id: str = ""


students = [
    Student(3.5, "Alice", "S001"),
    Student(3.9, "Bob", "S002"),
    Student(3.2, "Charlie", "S003"),
]
students.sort()   # sort by gpa (first field) thanks to order=True
print("\nSorted students:")
for s in students:
    print(f"  {s}")

# frozen=True means immutable -- trying to change raises an error:
try:
    students[0].gpa = 4.0
except AttributeError:
    print("Frozen error: cannot modify frozen dataclass")

# Because frozen=True makes it hashable, we can use it in a set:
student_set = {Student(3.5, "Alice"), Student(3.9, "Bob")}
print(f"Student set has {len(student_set)} students")


# -------------------------------------------------------------
# 1.3 - field() for Mutable Defaults and Metadata
# -------------------------------------------------------------
# WARNING: You can NOT use a mutable default like items: list = []
# because all instances would share the SAME list!
# Use field(default_factory=list) instead.
#
# field() also supports:
#   - repr=False    -> hide this field from __repr__
#   - compare=False -> exclude from __eq__ and ordering
#   - hash=False    -> exclude from __hash__
#   - metadata={}   -> attach extra info (validation rules, etc.)

@dataclass
class ShoppingCart:
    """
    field(default_factory=list) creates a NEW empty list for
    each ShoppingCart instance.  Without it, all carts would
    share the same list -- a common beginner bug!

    metadata is a read-only dict you can attach to any field.
    It doesn't affect behaviour, but tools and libraries can
    read it for validation, serialisation, documentation, etc.
    """
    owner: str = field(metadata={"description": "Cart owner name"})
    items: list = field(
        default_factory=list,
        metadata={"description": "List of {item, price} dicts"}
    )
    discount: float = field(
        default=0.0,
        metadata={"min": 0.0, "max": 1.0, "description": "Discount rate"}
    )
    _total_cache: float = field(
        default=0.0, repr=False, compare=False
    )

    def add(self, item, price):
        self.items.append({"item": item, "price": price})

    def total(self):
        raw = sum(i["price"] for i in self.items)
        return raw * (1 - self.discount)


cart = ShoppingCart("Alice", discount=0.1)
cart.add("Book", 15.99)
cart.add("Pen", 2.50)
print(f"\n{cart.owner}'s cart: "
      f"{len(cart.items)} items, total=${cart.total():.2f}")

# Inspecting field metadata at runtime:
print("\nField metadata for ShoppingCart:")
for f in fields(ShoppingCart):
    if f.metadata:
        print(f"  {f.name}: {dict(f.metadata)}")


# -------------------------------------------------------------
# 1.4 - __post_init__: Logic After Creation
# -------------------------------------------------------------
# Sometimes you need to compute something AFTER __init__ runs.
# __post_init__ is called automatically right after __init__.
#
# Common uses:
#   - Validate that fields are consistent
#   - Compute derived values from other fields
#   - Normalise data (e.g., strip whitespace, lowercase)

@dataclass
class Temperature:
    """Stores temperature and auto-computes the other scale.

    __post_init__ runs AFTER __init__, so self.celsius and
    self.scale are already set when it executes.  We use it
    to compute fahrenheit from celsius (or vice versa).
    """
    celsius: float = 0.0
    scale: str = "C"
    fahrenheit: float = field(init=False)
    category: str = field(init=False)

    def __post_init__(self):
        # If user provided Fahrenheit scale, convert
        if self.scale.upper() == "F":
            self.fahrenheit = self.celsius  # user actually gave F
            self.celsius = (self.fahrenheit - 32) * 5 / 9
        else:
            self.fahrenheit = self.celsius * 9 / 5 + 32

        # Categorise the temperature
        if self.celsius <= 0:
            self.category = "freezing"
        elif self.celsius <= 15:
            self.category = "cold"
        elif self.celsius <= 25:
            self.category = "comfortable"
        elif self.celsius <= 35:
            self.category = "hot"
        else:
            self.category = "extreme"


temp1 = Temperature(100)
print(f"\n{temp1.celsius}C = {temp1.fahrenheit}F ({temp1.category})")

temp2 = Temperature(72, scale="F")
print(f"{temp2.fahrenheit}F = {temp2.celsius:.1f}C ({temp2.category})")


# Another __post_init__ example: validation
@dataclass
class DateRange:
    """Validates that start_date comes before end_date.

    __post_init__ is the perfect place for cross-field validation
    because all fields are already set.
    """
    start_date: str
    end_date: str

    def __post_init__(self):
        if self.start_date > self.end_date:
            raise ValueError(
                f"start_date ({self.start_date}) must be "
                f"before end_date ({self.end_date})"
            )


dr = DateRange("2025-01-01", "2025-12-31")
print(f"\nValid range: {dr}")

try:
    bad = DateRange("2025-12-31", "2025-01-01")
except ValueError as e:
    print(f"Validation error: {e}")


# -------------------------------------------------------------
# 1.5 - Dataclass Inheritance
# -------------------------------------------------------------
# Dataclasses support inheritance.  The child class gets all
# parent fields PLUS its own fields.  The __init__ includes
# all fields from parent + child, in order.
#
# RULE: Parent fields with defaults must come before child
# fields WITHOUT defaults.  Otherwise you'd have a required
# parameter after an optional one in __init__, which is invalid.

@dataclass
class Vehicle:
    """Base dataclass for all vehicles."""
    make: str
    model: str
    year: int
    color: str = "white"


@dataclass
class Car(Vehicle):
    """Car adds doors and trunk_size to Vehicle fields.

    Because Vehicle.color has a default, ALL Car fields must
    also have defaults (required params can't follow optional).
    """
    doors: int = 4
    trunk_size: float = 400.0  # litres


@dataclass
class ElectricCar(Car):
    """ElectricCar adds battery info to Car fields."""
    battery_kwh: float = 75.0
    range_km: float = 400.0


print("\nDataclass inheritance:")
my_car = Car("Toyota", "Corolla", 2024)
print(f"  Car: {my_car}")

my_ev = ElectricCar(
    "Tesla", "Model 3", 2024, "red",
    doors=4, battery_kwh=82.0, range_km=550.0
)
print(f"  EV: {my_ev}")


# -------------------------------------------------------------
# 1.6 - Utility Functions: asdict, astuple
# -------------------------------------------------------------
# asdict()   -> converts a dataclass instance to a dictionary
# astuple()  -> converts a dataclass instance to a tuple
# These are useful for serialisation (JSON, databases, etc.)

print("\nConversion utilities:")
point_dict = asdict(Point(3, 4))
print(f"  asdict: {point_dict}")         # {'x': 3, 'y': 4}

point_tuple = astuple(Point(3, 4))
print(f"  astuple: {point_tuple}")       # (3, 4)

# asdict is great for JSON serialisation:
car_json = json.dumps(asdict(my_car), indent=2)
print(f"  Car as JSON:\n{car_json}")
print()


# =============================================================
# 2 - Enums -- Named Constants
# =============================================================
# An Enum (enumeration) is a set of FIXED, NAMED constants.
#
# WHY USE ENUMS instead of plain strings or numbers?
#   - Prevents typos: Status.ACTIVE can't be misspelled
#   - IDE auto-complete works
#   - You can iterate over all values
#   - Much clearer than magic numbers (1, 2, 3...)
#   - Type safety: Status.ACTIVE != "active"
#
# REAL-WORLD ANALOGY:
#   Think of a traffic light.  It has exactly 3 states:
#   RED, YELLOW, GREEN.  Not "reddish" or "greenish".
#   Enums enforce these exact, limited choices.
#
# Each enum member has a .name (string) and .value.


# -------------------------------------------------------------
# 2.1 - Basic Enum
# -------------------------------------------------------------

class Color(Enum):
    """Simple enum with integer values."""
    RED = 1
    GREEN = 2
    BLUE = 3
    YELLOW = 4


class Direction(Enum):
    """auto() assigns sequential values automatically.
    Use auto() when you don't care about the exact values --
    you just want unique constants.
    """
    NORTH = auto()   # 1
    SOUTH = auto()   # 2
    EAST = auto()    # 3
    WEST = auto()    # 4


class Status(Enum):
    """String values -- useful for database/API fields.
    When your enum values need to be human-readable or
    stored in a database, use string values.
    """
    PENDING = "pending"
    ACTIVE = "active"
    SUSPENDED = "suspended"
    DELETED = "deleted"


# Usage
print(f"Color.RED = {Color.RED}")              # Color.RED
print(f"Color.RED.name = {Color.RED.name}")    # RED
print(f"Color.RED.value = {Color.RED.value}")  # 1

# Lookup by value:
print(f"Color(2) = {Color(2)}")                # Color.GREEN

# Lookup by name:
print(f"Color['BLUE'] = {Color['BLUE']}")      # Color.BLUE

# Enum comparison -- use == with enum members, NOT string compare
status = Status.ACTIVE
if status == Status.ACTIVE:
    print(f"Status is: {status.value}")

# IMPORTANT: Enums are NOT equal to their values!
print(f"Status.ACTIVE == 'active': {Status.ACTIVE == 'active'}")  # False

# Iteration -- loop over all possible values
print("\nAll directions:")
for d in Direction:
    print(f"  {d.name} = {d.value}")


# -------------------------------------------------------------
# 2.2 - Enum Methods and Properties
# -------------------------------------------------------------
# Enums can have methods just like regular classes!
# This is useful for attaching behaviour to each constant.

class Planet(Enum):
    """Each planet has mass (kg) and radius (m).
    We can add methods to compute useful things.
    """
    MERCURY = (3.303e+23, 2.4397e6)
    VENUS = (4.869e+24, 6.0518e6)
    EARTH = (5.976e+24, 6.37814e6)
    MARS = (6.421e+23, 3.3972e6)

    def __init__(self, mass, radius):
        self.mass = mass
        self.radius = radius

    @property
    def surface_gravity(self):
        """Compute surface gravity: G * mass / radius^2."""
        G = 6.67300e-11
        return G * self.mass / (self.radius * self.radius)

    def weight_on(self, earth_weight):
        """What would you weigh on this planet?"""
        return earth_weight * self.surface_gravity / 9.81


print("\nPlanet enum with methods:")
for planet in Planet:
    weight = planet.weight_on(70)
    print(f"  {planet.name}: gravity={planet.surface_gravity:.2f} "
          f"m/s^2, 70kg person weighs {weight:.1f}kg")


# Enum with descriptive method
class HttpStatus(Enum):
    """HTTP status codes with descriptions."""
    OK = 200
    NOT_FOUND = 404
    SERVER_ERROR = 500
    UNAUTHORIZED = 401
    FORBIDDEN = 403

    def describe(self):
        """Return a human-readable description."""
        descriptions = {
            200: "Success",
            404: "Not Found",
            500: "Internal Server Error",
            401: "Unauthorized",
            403: "Forbidden",
        }
        return descriptions.get(self.value, "Unknown")

    @property
    def is_error(self):
        return self.value >= 400


print("\nHTTP status enum:")
for hs in HttpStatus:
    error_marker = " [ERROR]" if hs.is_error else ""
    print(f"  {hs.value}: {hs.describe()}{error_marker}")


# -------------------------------------------------------------
# 2.3 - IntEnum: Integer-Compatible Enums
# -------------------------------------------------------------
# Regular Enum members are NOT integers -- you can't do math
# with them.  IntEnum members ARE integers, so you can use
# them in arithmetic and comparisons with plain ints.
#
# Use IntEnum when you need backward compatibility with code
# that expects plain integers.

class Priority(IntEnum):
    """IntEnum members can be used as integers.
    This is useful when interacting with C libraries,
    databases, or legacy code that uses integer constants.
    """
    LOW = 1
    MEDIUM = 2
    HIGH = 3
    CRITICAL = 4


print("\nIntEnum (integer-compatible):")
print(f"  Priority.HIGH = {Priority.HIGH}")
print(f"  Priority.HIGH == 3: {Priority.HIGH == 3}")    # True!
print(f"  Priority.HIGH > Priority.LOW: "
      f"{Priority.HIGH > Priority.LOW}")
print(f"  Priority.HIGH + 1 = {Priority.HIGH + 1}")     # 4

# Sorting works naturally with IntEnum:
tasks = [
    ("Fix typo", Priority.LOW),
    ("Server down", Priority.CRITICAL),
    ("New feature", Priority.MEDIUM),
]
tasks.sort(key=lambda t: t[1], reverse=True)
print("  Tasks by priority:")
for task_name, priority in tasks:
    print(f"    [{priority.name}] {task_name}")


# -------------------------------------------------------------
# 2.4 - Flag Enum: Combinable Options
# -------------------------------------------------------------
# Flag enums let you COMBINE multiple options using | (OR).
# Each value must be a power of 2 (1, 2, 4, 8, ...) so they
# can be combined with bitwise operations.
#
# REAL-WORLD ANALOGY:
#   File permissions in Unix: read=4, write=2, execute=1.
#   A file can be read+write (6), read+execute (5), etc.
#   Flag enum works exactly like this.

class Permission(Flag):
    """File permissions as combinable flags.

    Each permission is a power of 2, so they can be combined
    with | (OR) and checked with & (AND).
    """
    READ = auto()      # 1
    WRITE = auto()     # 2
    EXECUTE = auto()   # 4

    # Common combinations
    READ_WRITE = READ | WRITE
    ALL = READ | WRITE | EXECUTE


print("\nFlag enum (combinable permissions):")

# Combine permissions with |
user_perms = Permission.READ | Permission.WRITE
print(f"  User permissions: {user_perms}")

# Check if a permission is set with &
if Permission.READ in user_perms:
    print("  User can READ")
if Permission.EXECUTE not in user_perms:
    print("  User cannot EXECUTE")

# Use predefined combinations
admin_perms = Permission.ALL
print(f"  Admin permissions: {admin_perms}")
print(f"  Admin can write: {Permission.WRITE in admin_perms}")


# Another Flag example: days of the week
class Weekday(Flag):
    """Days as flags -- combine to represent schedules."""
    MON = auto()
    TUE = auto()
    WED = auto()
    THU = auto()
    FRI = auto()
    SAT = auto()
    SUN = auto()

    WEEKDAYS = MON | TUE | WED | THU | FRI
    WEEKEND = SAT | SUN


print("\nWeekday flags:")
gym_days = Weekday.MON | Weekday.WED | Weekday.FRI
print(f"  Gym days: {gym_days}")
print(f"  Gym on Monday: {Weekday.MON in gym_days}")
print(f"  Gym on Tuesday: {Weekday.TUE in gym_days}")


# -------------------------------------------------------------
# 2.5 - @unique Decorator and Enum in Dataclasses
# -------------------------------------------------------------
# @unique ensures no two members share the same value.
# Without it, duplicate values create aliases (two names for
# the same member), which can be confusing.

@unique
class ErrorCode(Enum):
    """@unique prevents accidental duplicate values."""
    NOT_FOUND = 404
    UNAUTHORIZED = 401
    FORBIDDEN = 403
    # ALSO_NOT_FOUND = 404  # This would raise ValueError!


# Combining enums with dataclasses -- a powerful pattern
@dataclass
class Task:
    """Dataclass with enum fields for type-safe status tracking."""
    title: str
    status: Status = Status.PENDING
    priority: Priority = Priority.MEDIUM

    def activate(self):
        self.status = Status.ACTIVE

    def __str__(self):
        return (
            f"[{self.status.value}] "
            f"({self.priority.name}) {self.title}"
        )


task = Task("Write report")
print(f"\n{task}")                 # [pending] (MEDIUM) Write report
task.activate()
task.priority = Priority.HIGH
print(task)                        # [active] (HIGH) Write report
print()


# =============================================================
#  EXERCISES
# =============================================================
"""
EXERCISE 1 - Dataclass: Student Grade Tracker
----------------------------------------------
Create dataclasses:
  - Course(name: str, credit_hours: int, grade: float)
    Use __post_init__ to validate that grade is between 0.0-4.0
    and credit_hours is between 1-6.
  - Student(name: str, student_id: str, courses: list[Course])
    Use field(default_factory=list) for courses.
    Add methods:
      - add_course(course) -> adds a Course
      - gpa() -> weighted average: sum(grade*credits)/sum(credits)
      - honor_roll() -> True if gpa >= 3.5
    Use frozen=True for Course (grades shouldn't change).

Test with at least 3 students and 4 courses each.
Print a grade report sorted by GPA.


EXERCISE 2 - Enum State Machine: Order Processing
--------------------------------------------------
Create an OrderStatus enum with states:
  CREATED, PAID, SHIPPED, DELIVERED, CANCELLED, REFUNDED

Create an Order dataclass with:
  - order_id, customer, items (list), status (OrderStatus)
  - A transitions dict that defines valid state changes:
    CREATED -> PAID or CANCELLED
    PAID -> SHIPPED or REFUNDED
    SHIPPED -> DELIVERED
    (DELIVERED and CANCELLED and REFUNDED are final states)
  - advance(new_status) method that checks valid transitions
    Raise ValueError for invalid transitions

Test: create an order, advance through states, try invalid
transitions (e.g., CREATED -> DELIVERED should fail).


EXERCISE 3 - Dataclass Inheritance: Employee Hierarchy
------------------------------------------------------
Create a hierarchy using dataclass inheritance:
  - Employee(name, employee_id, base_salary)
    Method: total_compensation() -> base_salary
  - Manager(Employee) adds: department, bonus_pct (default 0.15)
    Override: total_compensation() includes bonus
  - Engineer(Employee) adds: tech_stack (list), stock_options
    Override: total_compensation() includes stock_options
  - Director(Manager) adds: budget, company_car (bool)
    Override: total_compensation() includes car allowance

Use __post_init__ to validate salary > 0.
Use asdict() to export an employee to JSON.
Create 5 employees of different types, sort by compensation.


EXERCISE 4 - Flag Enum: User Roles & Permissions
-------------------------------------------------
Create a Permission Flag enum: CREATE, READ, UPDATE, DELETE
Create a Role enum with predefined permission combinations:
  VIEWER = READ only
  EDITOR = CREATE | READ | UPDATE
  ADMIN = CREATE | READ | UPDATE | DELETE
  MODERATOR = READ | UPDATE | DELETE

Create a User dataclass with name and permissions (Permission).
Add methods:
  - has_permission(perm) -> True if user has that permission
  - grant(perm) -> add a permission
  - revoke(perm) -> remove a permission

Test: create users with different roles, check permissions,
grant/revoke individual permissions.


EXERCISE 5 - Advanced Dataclass: Configuration System
-----------------------------------------------------
Create a configuration system using dataclasses:
  - DatabaseConfig(host, port, name, user, password)
    Use field(repr=False) for password (don't print it!)
    Use __post_init__ to validate port is 1-65535
  - CacheConfig(backend: str, ttl: int, max_size: int)
    backend must be one of: "redis", "memcached", "local"
  - AppConfig(debug: bool, db: DatabaseConfig, cache: CacheConfig)
    Method: to_dict() -> nested dict (use asdict)
    Method: to_json() -> JSON string
    Class method: from_dict(data) -> create AppConfig from dict

Bonus: Add field metadata for documentation, then write a
function that prints all config fields with their metadata
descriptions.
"""
