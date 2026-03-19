"""
=============================================================
  TOPIC 7 — ABSTRACTION  (Soyutlama)
=============================================================
Abstraction means hiding complex implementation details and
exposing only the essential interface.

REAL-WORLD ANALOGY:
  When you drive a car, you use the steering wheel, pedals,
  and gear stick.  You don't need to understand how the engine,
  transmission, or fuel injection works internally.  The car
  ABSTRACTS away the complexity behind a simple interface.

Two main tools in Python:
  1. Abstract Base Classes (ABC)  -- from the `abc` module
  2. Interfaces / Protocols       -- duck typing + ABC

An abstract class:
  - Cannot be instantiated directly (you can't create Shape())
  - Has one or more abstract methods (no implementation)
  - Forces subclasses to implement those methods
  - Can also have concrete (implemented) methods that all
    subclasses share

Think of it as a CONTRACT: "If you inherit from me, you MUST
implement these methods.  If you don't, Python will raise an
error when you try to create an instance."
"""

from abc import ABC, abstractmethod
import math


# =============================================================
# 1 - Basic Abstract Class
# =============================================================
# To create an abstract class:
#   1. Inherit from ABC (Abstract Base Class)
#   2. Mark methods with @abstractmethod
#
# Any method marked @abstractmethod has NO implementation in
# the base class -- subclasses MUST provide their own version.
# Methods WITHOUT @abstractmethod are "concrete" -- they have
# a default implementation that all subclasses inherit.

class Shape(ABC):
    """Abstract base class -- cannot be instantiated.

    This class says: "Every shape must have area() and perimeter().
    I don't know HOW to calculate them (that depends on the shape),
    but I REQUIRE that every shape can do it."
    """

    def __init__(self, color="black"):
        self.color = color

    @abstractmethod
    def area(self):
        """Every shape MUST implement area().
        The @abstractmethod decorator enforces this.
        """
        pass

    @abstractmethod
    def perimeter(self):
        """Every shape MUST implement perimeter()."""
        pass

    # Concrete method -- shared by ALL shapes (not abstract).
    # This method USES area() and perimeter(), which will be
    # provided by the subclass.  This is the power of abstraction:
    # we can write code that depends on methods that don't exist yet!
    def describe(self):
        return (f"{self.__class__.__name__} "
                f"(color={self.color}, area={self.area():.2f}, "
                f"perimeter={self.perimeter():.2f})")


# Trying to instantiate an abstract class FAILS:
try:
    s = Shape()
except TypeError as e:
    print(f"Cannot instantiate abstract class: {e}")
print()


# Concrete implementations -- these classes provide the
# missing area() and perimeter() methods:

class Rectangle(Shape):
    """A concrete shape -- implements all abstract methods."""

    def __init__(self, width, height, color="black"):
        super().__init__(color)
        self.width = width
        self.height = height

    def area(self):
        return self.width * self.height

    def perimeter(self):
        return 2 * (self.width + self.height)


class Circle(Shape):
    def __init__(self, radius, color="black"):
        super().__init__(color)
        self.radius = radius

    def area(self):
        return math.pi * self.radius ** 2

    def perimeter(self):
        return 2 * math.pi * self.radius


class Triangle(Shape):
    def __init__(self, a, b, c, color="black"):
        super().__init__(color)
        self.a, self.b, self.c = a, b, c

    def area(self):
        # Heron's formula for triangle area
        s = (self.a + self.b + self.c) / 2
        return math.sqrt(
            s * (s - self.a) * (s - self.b) * (s - self.c)
        )

    def perimeter(self):
        return self.a + self.b + self.c


shapes = [
    Rectangle(5, 3, "blue"),
    Circle(4, "red"),
    Triangle(3, 4, 5, "green"),
]

for shape in shapes:
    print(shape.describe())
print()


# =============================================================
# 2 - Incomplete Implementation -> Error
# =============================================================
# If a subclass doesn't implement ALL abstract methods, it too
# becomes abstract and CANNOT be instantiated.
# Python checks at instantiation time, not at class definition time.

class IncompleteShape(Shape):
    """Only implements area() but NOT perimeter()."""

    def area(self):
        return 0
    # perimeter() is NOT implemented!


try:
    s = IncompleteShape()
except TypeError as e:
    print(f"Incomplete implementation: {e}")
print()


# =============================================================
# 3 - Abstract Properties
# =============================================================
# You can also make PROPERTIES abstract.  This forces subclasses
# to define a specific attribute (via @property).
#
# SYNTAX: stack @property on top of @abstractmethod

class Vehicle(ABC):
    """Every vehicle must declare its type and fuel efficiency."""

    def __init__(self, brand, year):
        self.brand = brand
        self.year = year

    @property
    @abstractmethod
    def vehicle_type(self):
        """Each vehicle must declare its type as a property."""
        pass

    @abstractmethod
    def fuel_efficiency(self):
        """Return km per litre (or equivalent)."""
        pass

    def info(self):
        """Concrete method that uses abstract methods/properties."""
        return (f"{self.brand} ({self.year}) - {self.vehicle_type} - "
                f"{self.fuel_efficiency():.1f} km/L")


class Car(Vehicle):
    @property
    def vehicle_type(self):
        return "Car"

    def fuel_efficiency(self):
        return 15.0


class Bicycle(Vehicle):
    @property
    def vehicle_type(self):
        return "Bicycle"

    def fuel_efficiency(self):
        return float('inf')  # infinite -- no fuel needed!


car = Car("Toyota", 2024)
bike = Bicycle("Trek", 2023)
print(car.info())
print(bike.info())
print()


# =============================================================
# 4 - Abstract Class with Template Method Pattern
# =============================================================
# The base class defines the ALGORITHM STRUCTURE (the steps).
# Subclasses fill in the specific STEPS (the details).
#
# This is a very common design pattern:
#   1. clean the data  (abstract -- each processor cleans differently)
#   2. transform it    (abstract)
#   3. analyze it      (abstract)
#   4. output results  (concrete -- same output format for all)
#
# The base class controls the FLOW; subclasses control the DETAILS.

class DataProcessor(ABC):
    """Template Method Pattern.

    process() defines the skeleton (the order of steps).
    Subclasses customize each step by overriding the
    abstract methods.
    """

    def process(self, data):
        """The template method -- defines the workflow.
        This method is NOT abstract -- it calls abstract methods.
        """
        cleaned = self.clean(data)
        transformed = self.transform(cleaned)
        result = self.analyze(transformed)
        self.output(result)

    @abstractmethod
    def clean(self, data):
        """Step 1: clean the raw data."""
        pass

    @abstractmethod
    def transform(self, data):
        """Step 2: transform the cleaned data."""
        pass

    @abstractmethod
    def analyze(self, data):
        """Step 3: analyze the transformed data."""
        pass

    def output(self, result):
        """Step 4: output the result (concrete -- shared by all)."""
        print(f"  Result: {result}")


class NumberProcessor(DataProcessor):
    """Processes a list of mixed data -- extracts numbers,
    squares them, and returns the average.
    """

    def clean(self, data):
        # Remove non-numeric entries
        return [x for x in data if isinstance(x, (int, float))]

    def transform(self, data):
        # Square all numbers
        return [x ** 2 for x in data]

    def analyze(self, data):
        # Return the average
        return sum(data) / len(data) if data else 0


class TextProcessor(DataProcessor):
    """Processes a list of strings -- cleans whitespace,
    measures word lengths, and returns the average length.
    """

    def clean(self, data):
        return [s.strip().lower() for s in data if isinstance(s, str)]

    def transform(self, data):
        return [len(word) for word in data]

    def analyze(self, data):
        if not data:
            return "no data"
        return f"avg word length = {sum(data) / len(data):.1f}"


print("Number processing:")
num_proc = NumberProcessor()
num_proc.process([1, "bad", 2, 3, None, 4, 5])
# clean -> [1,2,3,4,5] -> transform -> [1,4,9,16,25] -> analyze -> 11.0

print("\nText processing:")
text_proc = TextProcessor()
text_proc.process(["Hello", "  World  ", "PYTHON", "Programming"])
print()


# =============================================================
# 5 - Interfaces via ABC (Multiple Abstract Classes)
# =============================================================
# Python doesn't have a dedicated 'interface' keyword like Java.
# You simulate interfaces using ABCs with ONLY abstract methods
# (no concrete methods, no state).
#
# A class can implement multiple interfaces by inheriting from
# multiple ABCs.  This lets you check capabilities:
#   isinstance(doc, Printable)  -> "can this object be printed?"

class Printable(ABC):
    """Interface: objects that can be converted to a string."""

    @abstractmethod
    def to_string(self):
        pass


class Saveable(ABC):
    """Interface: objects that can be saved to a file."""

    @abstractmethod
    def save(self, filename):
        pass


class Loadable(ABC):
    """Interface: objects that can be loaded from a file."""

    @abstractmethod
    def load(self, filename):
        pass


class Document(Printable, Saveable, Loadable):
    """Implements all three 'interfaces'.

    By inheriting from all three ABCs, Document promises
    that it can be printed, saved, and loaded.
    """

    def __init__(self, title, content=""):
        self.title = title
        self.content = content

    def to_string(self):
        return f"[{self.title}]\n{self.content}"

    def save(self, filename):
        return f"Document '{self.title}' saved to {filename}"

    def load(self, filename):
        return f"Document loaded from {filename}"


doc = Document("My Report", "This is the content...")
print(doc.to_string())
print(doc.save("report.txt"))
print(doc.load("report.txt"))

# Type checking with abstract interfaces:
print(f"\nIs Document Printable? {isinstance(doc, Printable)}")  # True
print(f"Is Document Saveable?  {isinstance(doc, Saveable)}")     # True
print()


# =============================================================
# 6 - Real-World Example: Payment Gateway
# =============================================================
# A payment gateway defines WHAT operations are available
# (connect, authenticate, charge, refund) without specifying
# HOW each provider implements them.
#
# This lets your code work with ANY payment provider --
# just swap StripeGateway for PayPalGateway and everything
# still works.

class PaymentGateway(ABC):
    """Abstract payment gateway interface.

    Any payment provider (Stripe, PayPal, etc.) must implement
    all four abstract methods.  The concrete process_payment()
    method shows the Template Method pattern again.
    """

    @abstractmethod
    def connect(self):
        pass

    @abstractmethod
    def authenticate(self, credentials):
        pass

    @abstractmethod
    def charge(self, amount, currency="USD"):
        pass

    @abstractmethod
    def refund(self, transaction_id, amount):
        pass

    def process_payment(self, credentials, amount):
        """Template method -- uses the abstract methods."""
        print(f"  [{self.__class__.__name__}]")
        self.connect()
        self.authenticate(credentials)
        result = self.charge(amount)
        return result


class StripeGateway(PaymentGateway):
    def connect(self):
        print("    Connecting to Stripe API...")

    def authenticate(self, credentials):
        print(f"    Authenticated with key: {credentials[:8]}...")

    def charge(self, amount, currency="USD"):
        print(f"    Charged ${amount:.2f} {currency} via Stripe")
        return {"status": "success", "gateway": "Stripe"}

    def refund(self, transaction_id, amount):
        return f"Refunded ${amount:.2f} for txn {transaction_id}"


class PayPalGateway(PaymentGateway):
    def connect(self):
        print("    Connecting to PayPal...")

    def authenticate(self, credentials):
        print(f"    Logged in as {credentials}")

    def charge(self, amount, currency="USD"):
        print(f"    Charged ${amount:.2f} {currency} via PayPal")
        return {"status": "success", "gateway": "PayPal"}

    def refund(self, transaction_id, amount):
        return f"PayPal refund ${amount:.2f} for {transaction_id}"


print("Payment processing:")
stripe = StripeGateway()
stripe.process_payment("sk_test_abc123xyz", 49.99)

print()
paypal = PayPalGateway()
paypal.process_payment("user@email.com", 29.99)
print()


# =============================================================
# 7 - @abstractmethod with @classmethod and @staticmethod
# =============================================================
# You can combine @abstractmethod with @classmethod or @staticmethod.
# ORDER MATTERS: @classmethod/@staticmethod goes on TOP,
# @abstractmethod goes below it.

class Serializer(ABC):
    """Abstract serializer -- forces subclasses to implement
    both serialize() and deserialize() as class methods.
    """

    @classmethod
    @abstractmethod
    def serialize(cls, data):
        """Convert data to string format."""
        pass

    @classmethod
    @abstractmethod
    def deserialize(cls, text):
        """Convert string back to data."""
        pass


class JSONSerializer(Serializer):
    @classmethod
    def serialize(cls, data):
        import json
        return json.dumps(data)

    @classmethod
    def deserialize(cls, text):
        import json
        return json.loads(text)


class CSVSerializer(Serializer):
    @classmethod
    def serialize(cls, data):
        return ",".join(str(x) for x in data)

    @classmethod
    def deserialize(cls, text):
        return text.split(",")


data = [1, 2, 3, 4, 5]
json_str = JSONSerializer.serialize(data)
csv_str = CSVSerializer.serialize(data)
print(f"JSON: {json_str}")
print(f"CSV:  {csv_str}")
print(f"JSON back: {JSONSerializer.deserialize(json_str)}")
print(f"CSV back:  {CSVSerializer.deserialize(csv_str)}")
print()


# =============================================================
#  EXERCISES
# =============================================================
"""
EXERCISE 1 - Animal Sounds (Abstract)
---------------------------------------
Create an abstract class `Animal` with:
  - abstract method speak()
  - abstract method move()
  - abstract property habitat
  - concrete method info() -> "{name} lives in {habitat}"
Implement: Dog, Eagle, Fish (at least 3 animals).
Try to instantiate Animal directly -- verify it fails.


EXERCISE 2 - Database Interface
---------------------------------
Create an abstract class `Database` with:
  - abstract: connect(), disconnect(), execute(query)
  - concrete: run_query(query) that connects -> executes -> disconnects
Implement:
  - MySQLDatabase(host, port)
  - SQLiteDatabase(filename)
  - MemoryDatabase()


EXERCISE 3 - Plugin System
----------------------------
Create an abstract class `Plugin` with:
  - abstract property name
  - abstract property version
  - abstract method activate()
  - abstract method deactivate()
  - concrete method info() -> "Plugin: {name} v{version}"

Create 3 plugins (e.g., SpellChecker, DarkTheme, AutoSave).
Create a PluginManager class with:
  - install(plugin), uninstall(plugin_name)
  - activate_all(), deactivate_all()
  - list_plugins()


EXERCISE 4 - Report Generator (Template Method)
-------------------------------------------------
Create an abstract class `ReportGenerator` with template method
generate() that calls:  gather_data -> process_data -> format_report
Implement:
  - SalesReport -- reads sales data, calculates totals, outputs table
  - InventoryReport -- reads inventory, finds low stock, outputs list
  - UserReport -- reads user data, finds active users, outputs summary


EXERCISE 5 - File Converter
-----------------------------
Create an abstract class `FileConverter` with:
  - abstract: read_input(filepath), convert(data),
              write_output(filepath, data)
  - concrete: process(input_path, output_path)
              -- reads -> converts -> writes

Implement:
  - UpperCaseConverter -- converts text to uppercase
  - WordCountConverter -- converts text to word count report
  - ReverseConverter -- reverses each line
"""
