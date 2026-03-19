"""
=============================================================
  TOPIC 2 — ATTRIBUTES & METHODS IN DEPTH
=============================================================
This file dives deeper into:
  - Instance attributes vs class attributes
  - Instance methods, class methods, static methods
  - Properties (getters / setters)
  - Dynamic attributes (getattr, setattr, hasattr, delattr)

Understanding these distinctions is essential for writing
clean, Pythonic classes.
"""

import math


# =============================================================
# 1 - Instance Attributes vs Class Attributes — Deep Dive
# =============================================================
# Imagine a company where every employee works for the same company
# (class attribute), but each has their own name and salary
# (instance attributes).
#
# KEY RULE:
#   - READING an attribute via an instance (e1.company) looks at the
#     instance first; if not found, falls back to the class.
#   - WRITING via an instance (e1.company = "X") always creates
#     a NEW instance attribute, leaving the class attribute untouched.

class Employee:
    # Class attributes — shared state across all instances
    company = "TechCorp"
    employee_count = 0       # tracks how many employees exist

    def __init__(self, name, salary):
        # Instance attributes — unique per object
        self.name = name
        self.salary = salary
        # We modify the CLASS attribute (Employee.employee_count),
        # not an instance attribute — so the count is shared.
        Employee.employee_count += 1


e1 = Employee("Alice", 75000)
e2 = Employee("Bob", 65000)
e3 = Employee("Charlie", 80000)

print(f"Company: {Employee.company}")               # TechCorp
print(f"Total employees: {Employee.employee_count}")  # 3

# Reading via instance falls back to the class attribute:
print(e1.company)    # TechCorp (reads from class)

# Writing via instance creates a NEW instance attribute that shadows it:
e1.company = "StartupInc"
print(e1.company)              # StartupInc (instance attribute)
print(e2.company)              # TechCorp   (still class attribute)
print(Employee.company)        # TechCorp   (class attribute unchanged)
print()


# =============================================================
# 2 - Instance Methods
# =============================================================
# The most common type of method.
# First parameter is always `self` -> operates on a specific instance.
#
# Think of 'self' as "this particular circle" — when you call
# c.area(), Python passes c as 'self' automatically.

class Circle:
    def __init__(self, radius):
        self.radius = radius

    def area(self):
        """Instance method — uses self.radius to compute the area.

        self.radius is unique to each Circle, so calling
        circle_a.area() and circle_b.area() returns different results
        based on each circle's own radius.
        """
        return math.pi * self.radius ** 2

    def circumference(self):
        """Instance method — computes the circumference (cevre)."""
        return 2 * math.pi * self.radius

    def scale(self, factor):
        """Instance method that modifies the object's state.

        Returning 'self' allows METHOD CHAINING, which means
        you can write: c.scale(2).scale(3) in one line.
        """
        self.radius *= factor
        return self   # returning self allows method chaining


c = Circle(5)
print(f"Area:          {c.area():.2f}")           # 78.54
print(f"Circumference: {c.circumference():.2f}")  # 31.42

# Method chaining — because scale() returns self, we can
# chain multiple calls on one line:
c.scale(2).scale(1.5)
print(f"After scaling: radius = {c.radius}")      # 15.0
print()


# =============================================================
# 3 - Class Methods  (@classmethod)
# =============================================================
# A class method receives the CLASS (cls) as its first argument
# instead of an instance (self).
#
# WHY USE THEM?
#   - To create "alternative constructors" — different ways to
#     create an object besides the normal __init__.
#   - To work with class-level data.
#
# SYNTAX:  Put @classmethod decorator above the method definition.
#          Use 'cls' (convention) instead of 'self'.

class Date:
    def __init__(self, year, month, day):
        self.year = year
        self.month = month
        self.day = day

    @classmethod
    def from_string(cls, date_string):
        """Alternative constructor: creates a Date from 'YYYY-MM-DD'.

        Instead of:  Date(2025, 12, 25)
        You can do:  Date.from_string("2025-12-25")

        'cls' is the Date class itself.  cls(...) is the same as Date(...).
        """
        year, month, day = map(int, date_string.split("-"))
        return cls(year, month, day)

    @classmethod
    def today(cls):
        """Another factory method — creates a Date for today."""
        import datetime
        t = datetime.date.today()
        return cls(t.year, t.month, t.day)

    def __str__(self):
        return f"{self.year:04d}-{self.month:02d}-{self.day:02d}"


d1 = Date(2024, 3, 15)
d2 = Date.from_string("2025-12-25")   # using class method
d3 = Date.today()                      # using class method

print(f"d1: {d1}")   # 2024-03-15
print(f"d2: {d2}")   # 2025-12-25
print(f"d3: {d3}")   # today's date
print()


# =============================================================
# 4 - Static Methods  (@staticmethod)
# =============================================================
# A static method does NOT receive self or cls.
# It's a regular function that lives inside a class purely
# for ORGANISATIONAL purposes — it's related to the class
# conceptually, but doesn't need access to instance or class data.
#
# WHEN TO USE:
#   - Utility/helper functions logically grouped with the class.
#   - If the function doesn't use self or cls, make it @staticmethod.

class MathUtils:
    """A collection of math helper functions.

    These could be standalone functions, but grouping them
    in a class keeps related utilities together.
    """

    @staticmethod
    def is_even(n):
        """Check if a number is even. No self/cls needed."""
        return n % 2 == 0

    @staticmethod
    def is_prime(n):
        """Check if a number is prime. No self/cls needed."""
        if n < 2:
            return False
        for i in range(2, int(n ** 0.5) + 1):
            if n % i == 0:
                return False
        return True

    @staticmethod
    def factorial(n):
        """Calculate n! (n factorial). No self/cls needed."""
        result = 1
        for i in range(2, n + 1):
            result *= i
        return result


# Called on the class — no instance needed
print(f"Is 7 even?  {MathUtils.is_even(7)}")      # False
print(f"Is 13 prime? {MathUtils.is_prime(13)}")    # True
print(f"5! = {MathUtils.factorial(5)}")            # 120
print()


# =============================================================
# 5 - Comparing the Three Method Types
# =============================================================
# This is one of the most important distinctions in OOP.
#
# +-----------------+------------------+---------------------------+
# | Type            | First parameter  | Can access                |
# +-----------------+------------------+---------------------------+
# | instance method | self             | instance + class          |
# | class method    | cls              | class only (not instance) |
# | static method   | (none)           | nothing automatically     |
# +-----------------+------------------+---------------------------+

class Demo:
    class_var = "I'm a class variable"

    def __init__(self, value):
        self.value = value

    def instance_method(self):
        """Can access: self (instance) + class via self.__class__"""
        return f"instance_method called -- self.value = {self.value}"

    @classmethod
    def class_method(cls):
        """Can access: cls (class) -- NOT a specific instance"""
        return f"class_method called -- cls.class_var = {cls.class_var}"

    @staticmethod
    def static_method():
        """Can access: nothing automatically -- just a namespaced function"""
        return "static_method called -- no self, no cls"


d = Demo(42)
print(d.instance_method())    # self.value = 42
print(Demo.class_method())    # cls.class_var = I'm a class variable
print(Demo.static_method())   # no self, no cls
print()


# =============================================================
# 6 - Properties  (@property) — Getters & Setters the Pythonic Way
# =============================================================
# In many languages you write explicit get_name()/set_name() methods.
# Python has a cleaner approach: PROPERTIES.
#
# A property lets you:
#   - Control what happens when someone READS an attribute (getter).
#   - Control what happens when someone WRITES to it (setter).
#   - Keep the simple syntax:  obj.celsius = 100  (no parentheses).
#
# WHY?  You can add VALIDATION without changing how the caller
# uses the attribute.  They still write obj.celsius = 100.

class Temperature:
    def __init__(self, celsius):
        # This goes through the setter below, so validation runs
        # even during __init__!
        self._celsius = celsius   # "private" by convention

    @property
    def celsius(self):
        """GETTER: called when you read obj.celsius

        Python sees 'obj.celsius' and calls this method behind the
        scenes, returning self._celsius.
        """
        return self._celsius

    @celsius.setter
    def celsius(self, value):
        """SETTER: called when you write obj.celsius = value

        Here we add validation: temperature can't go below
        absolute zero (-273.15 C).
        """
        if value < -273.15:
            raise ValueError(
                "Temperature below absolute zero is impossible!"
            )
        self._celsius = value

    @property
    def fahrenheit(self):
        """COMPUTED (read-only) property — no setter defined.

        Every time you access obj.fahrenheit, it calculates
        the value on the fly from self._celsius.
        """
        return self._celsius * 9 / 5 + 32


t = Temperature(25)
print(f"{t.celsius} C = {t.fahrenheit} F")   # 25 C = 77.0 F

t.celsius = 100                               # uses the setter
print(f"{t.celsius} C = {t.fahrenheit} F")   # 100 C = 212.0 F

try:
    t.celsius = -300   # triggers ValueError — validation works!
except ValueError as e:
    print(f"Error: {e}")
print()


# =============================================================
# 7 - Dynamic Attribute Access (getattr, setattr, hasattr, delattr)
# =============================================================
# Sometimes you don't know the attribute name at write-time —
# it's stored in a variable (a string).  These built-in functions
# let you work with attributes using strings.
#
# hasattr(obj, "name")       -> True/False: does the attribute exist?
# getattr(obj, "name")       -> get value (like obj.name)
# getattr(obj, "x", default) -> get value or return default
# setattr(obj, "name", val)  -> set value (like obj.name = val)
# delattr(obj, "name")       -> delete (like del obj.name)

class Config:
    def __init__(self):
        self.debug = False
        self.version = "1.0"


cfg = Config()

# hasattr — check if attribute exists
print(hasattr(cfg, "debug"))      # True
print(hasattr(cfg, "verbose"))    # False

# getattr — get attribute by name (string), with optional default
print(getattr(cfg, "version"))           # "1.0"
print(getattr(cfg, "verbose", False))    # False (default)

# setattr — set attribute by name (creates it if it doesn't exist)
setattr(cfg, "verbose", True)
print(cfg.verbose)   # True

# delattr — delete attribute
delattr(cfg, "verbose")
print(hasattr(cfg, "verbose"))   # False
print()


# =============================================================
# 8 - __slots__ — Memory Optimisation
# =============================================================
# By default, Python stores instance attributes in a dictionary
# (__dict__), which is flexible but uses extra memory.
#
# __slots__ tells Python: "this class will ONLY have these attributes"
# Python then uses a more memory-efficient internal structure.
#
# TRADE-OFF: you can't add new attributes dynamically.
# USE WHEN: you create millions of small objects (e.g., points
# in a game, rows in a dataset).

class Point:
    __slots__ = ('x', 'y')   # only these attributes are allowed

    def __init__(self, x, y):
        self.x = x
        self.y = y


p = Point(3, 4)
print(f"Point({p.x}, {p.y})")   # Point(3, 4)

try:
    p.z = 5   # AttributeError — z not in __slots__
except AttributeError as e:
    print(f"Slots error: {e}")
print()


# =============================================================
#  EXERCISES
# =============================================================
"""
EXERCISE 1 - Employee Tracker
------------------------------
Create a class `Employee` with:
  - class attribute: raise_rate = 1.05 (5% raise)
  - instance attributes: name, salary
  - instance method apply_raise() -- multiplies salary by raise_rate
  - class method set_raise_rate(new_rate) -- changes the rate for all
  - static method is_workday(day) -- takes a datetime.date, returns
    False if Saturday/Sunday, True otherwise


EXERCISE 2 - Validated Attribute
---------------------------------
Create a class `Product` with:
  - attributes: name, _price (use property)
  - property price:
    - getter returns _price
    - setter rejects negative values (raise ValueError)
  - property discounted_price(discount_pct) -- oops, properties can't
    take extra args! So make this a regular method instead:
    discounted(pct) -> returns price * (1 - pct/100)


EXERCISE 3 - Pizza Builder (Method Chaining)
---------------------------------------------
Create a class `Pizza` where every customisation method returns self:
  p = Pizza("medium")
  p.add_topping("mushrooms").add_topping("olives").set_sauce("bbq")
  print(p)  # Medium pizza, bbq sauce, toppings: mushrooms, olives


EXERCISE 4 - Vector Class
--------------------------
Create a class `Vector` with __slots__ = ('x', 'y') and:
  - class method from_tuple(t) -> Vector from a (x, y) tuple
  - class method zero() -> Vector(0, 0)
  - instance method magnitude() -> sqrt(x^2 + y^2)
  - static method dot(v1, v2) -> v1.x*v2.x + v1.y*v2.y
  - __str__ -> "Vector(x, y)"


EXERCISE 5 - Configuration Manager
------------------------------------
Create a class `ConfigManager` that:
  - stores settings in a dict called _settings
  - has get(key, default=None) using getattr-like logic
  - has set(key, value)
  - has delete(key) -- raises KeyError if not found
  - has all_settings() -- returns a copy of the dict
  - class method from_dict(d) -- creates ConfigManager pre-loaded
    with a dictionary of settings
"""
