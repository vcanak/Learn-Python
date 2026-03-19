"""
=============================================================
  TOPIC 11 — SOLID PRINCIPLES
=============================================================
The SOLID principles are five design guidelines that help you
write code that is:
  - Easy to understand
  - Easy to change
  - Easy to extend
  - Easy to test
  - Resistant to bugs

The acronym:
  S - Single Responsibility Principle (SRP)
  O - Open/Closed Principle (OCP)
  L - Liskov Substitution Principle (LSP)
  I - Interface Segregation Principle (ISP)
  D - Dependency Inversion Principle (DIP)

These principles were introduced by Robert C. Martin ("Uncle Bob")
and are considered foundational for good object-oriented design.

WHY SHOULD BEGINNERS CARE?
  When your project is 100 lines, any design works.  But when
  it grows to 1,000 or 10,000 lines, bad design makes every
  change painful.  SOLID principles prevent that pain by
  teaching you to write code that WELCOMES change instead of
  fighting it.

Each section below includes:
  - What the principle means (plain English)
  - A real-world analogy
  - A BAD example (violating the principle)
  - A GOOD example (following the principle)
  - How to spot violations
"""

from abc import ABC, abstractmethod


# =============================================================
# SECTION 1 — S: SINGLE RESPONSIBILITY PRINCIPLE (SRP)
# =============================================================
# "A class should have only ONE reason to change."
#
# WHAT IT MEANS:
#   Each class should do ONE thing and do it well.  If a class
#   handles user data AND sends emails AND writes logs, it has
#   THREE reasons to change -- that's three times the risk of
#   bugs when you modify it.
#
# REAL-WORLD ANALOGY:
#   Imagine a restaurant where the chef also does the accounting,
#   fixes the plumbing, and manages the website.  If any ONE of
#   those areas has a problem, the chef is overwhelmed and the
#   food (the core job) suffers.  Better to have specialists:
#   a chef for cooking, an accountant for money, a plumber for
#   pipes.  Each person has ONE responsibility.
#
# HOW TO SPOT VIOLATIONS:
#   If you can describe a class using "AND" -- "this class
#   handles users AND sends emails AND logs events" -- it
#   probably violates SRP.  Each "AND" suggests a separate class.


# --- BAD EXAMPLE: One class doing everything ---
# This class manages user data, sends emails, saves to database,
# AND generates reports.  If the email format changes, you have
# to modify the same class that handles database logic.  Risky!

class UserManagerBad:
    """BAD: This class has FOUR responsibilities.

    1. Managing user data (add, find)
    2. Sending emails (welcome email)
    3. Saving to database (simulated)
    4. Generating reports

    Any change to email format, database schema, or report
    layout requires modifying THIS class.  That's fragile.
    """

    def __init__(self):
        self.users = []

    def add_user(self, name, email):
        user = {"name": name, "email": email}
        self.users.append(user)
        # Responsibility 2: sending email (mixed in!)
        self._send_welcome_email(user)
        # Responsibility 3: saving to DB (mixed in!)
        self._save_to_database(user)
        return user

    def _send_welcome_email(self, user):
        print(f"  [BAD] Sending email to {user['email']}: "
              f"Welcome, {user['name']}!")

    def _save_to_database(self, user):
        print(f"  [BAD] Saving {user['name']} to database...")

    def find_user(self, name):
        for u in self.users:
            if u["name"] == name:
                return u
        return None

    def generate_report(self):
        # Responsibility 4: reporting (also mixed in!)
        print(f"  [BAD] Report: {len(self.users)} users total")
        for u in self.users:
            print(f"    - {u['name']} ({u['email']})")


print("=" * 60)
print("SECTION 1: Single Responsibility Principle (SRP)")
print("=" * 60)

print("\nBAD example (one class does everything):")
bad_mgr = UserManagerBad()
bad_mgr.add_user("Alice", "alice@example.com")
bad_mgr.add_user("Bob", "bob@example.com")
bad_mgr.generate_report()


# --- GOOD EXAMPLE: Each class has ONE responsibility ---
# Now each concern is isolated.  You can change the email
# system without touching user management or reporting.

class UserRepository:
    """GOOD: Only manages user data storage.

    This class has ONE reason to change: if the way we
    store or retrieve users changes.
    """

    def __init__(self):
        self.users = []

    def add(self, user):
        self.users.append(user)

    def find_by_name(self, name):
        for u in self.users:
            if u["name"] == name:
                return u
        return None

    def get_all(self):
        return self.users.copy()


class EmailService:
    """GOOD: Only handles sending emails.

    This class has ONE reason to change: if the email
    format or delivery mechanism changes.
    """

    def send_welcome(self, user):
        print(f"  [GOOD] Email to {user['email']}: "
              f"Welcome, {user['name']}!")

    def send_notification(self, user, message):
        print(f"  [GOOD] Email to {user['email']}: {message}")


class DatabaseService:
    """GOOD: Only handles database operations.

    This class has ONE reason to change: if the database
    technology or schema changes.
    """

    def save_user(self, user):
        print(f"  [GOOD] DB: Saving {user['name']}...")

    def delete_user(self, user):
        print(f"  [GOOD] DB: Deleting {user['name']}...")


class UserReportService:
    """GOOD: Only handles report generation.

    This class has ONE reason to change: if the report
    format or content changes.
    """

    def __init__(self, user_repo):
        self.user_repo = user_repo

    def generate(self):
        users = self.user_repo.get_all()
        print(f"  [GOOD] Report: {len(users)} users total")
        for u in users:
            print(f"    - {u['name']} ({u['email']})")


class UserManager:
    """GOOD: Orchestrates the other services.

    This is a "coordinator" -- it delegates to specialists.
    Each specialist can be changed, tested, or replaced
    independently.
    """

    def __init__(self, repo, email_svc, db_svc):
        self.repo = repo
        self.email_svc = email_svc
        self.db_svc = db_svc

    def add_user(self, name, email):
        user = {"name": name, "email": email}
        self.repo.add(user)
        self.db_svc.save_user(user)
        self.email_svc.send_welcome(user)
        return user


print("\nGOOD example (separated responsibilities):")
repo = UserRepository()
email_svc = EmailService()
db_svc = DatabaseService()
mgr = UserManager(repo, email_svc, db_svc)

mgr.add_user("Alice", "alice@example.com")
mgr.add_user("Bob", "bob@example.com")

report_svc = UserReportService(repo)
report_svc.generate()
print()


# =============================================================
# SECTION 2 — O: OPEN/CLOSED PRINCIPLE (OCP)
# =============================================================
# "Software entities should be OPEN for extension but CLOSED
#  for modification."
#
# WHAT IT MEANS:
#   You should be able to add NEW behaviour to a system without
#   changing EXISTING code.  New features = new code, not edited
#   old code.
#
# REAL-WORLD ANALOGY:
#   Think of a USB port on your computer.  You can plug in a
#   keyboard, mouse, webcam, hard drive -- ANYTHING that speaks
#   USB.  The computer doesn't need to be rewired or opened up
#   for each new device.  The USB interface is CLOSED for
#   modification but OPEN for extension (new devices).
#
# HOW TO SPOT VIOLATIONS:
#   If adding a new type/feature requires modifying an existing
#   if/elif chain or switch statement, you're probably violating
#   OCP.  Each new type means editing existing code.

print("=" * 60)
print("SECTION 2: Open/Closed Principle (OCP)")
print("=" * 60)


# --- BAD EXAMPLE: if/elif chain for each type ---
# Every time you add a new shape, you must modify calculate_area.
# If you forget, it silently returns 0.  Dangerous!

class AreaCalculatorBad:
    """BAD: Must modify this class for every new shape.

    Adding Triangle means editing calculate_area().
    Adding Pentagon means editing it again.
    This class is NOT closed for modification.
    """

    def calculate_area(self, shape):
        if shape["type"] == "circle":
            return 3.14159 * shape["radius"] ** 2
        elif shape["type"] == "rectangle":
            return shape["width"] * shape["height"]
        elif shape["type"] == "triangle":
            return 0.5 * shape["base"] * shape["height"]
        # Every new shape = another elif here!
        # What if someone forgets?  Silent bug.
        return 0


print("\nBAD example (if/elif chain):")
calc_bad = AreaCalculatorBad()
shapes_bad = [
    {"type": "circle", "radius": 5},
    {"type": "rectangle", "width": 4, "height": 6},
    {"type": "triangle", "base": 3, "height": 8},
]
for s in shapes_bad:
    print(f"  {s['type']}: area = {calc_bad.calculate_area(s):.2f}")


# --- GOOD EXAMPLE: Polymorphism (each shape knows its area) ---
# To add a new shape, you just create a new class.
# ZERO changes to existing code!

class Shape(ABC):
    """Abstract base: every shape must implement area().

    This is the "contract" that makes OCP work.
    AreaCalculator depends on this contract, not on
    specific shapes.
    """

    @abstractmethod
    def area(self):
        pass

    @abstractmethod
    def describe(self):
        pass


class Circle(Shape):
    def __init__(self, radius):
        self.radius = radius

    def area(self):
        return 3.14159 * self.radius ** 2

    def describe(self):
        return f"Circle(r={self.radius})"


class Rectangle(Shape):
    def __init__(self, width, height):
        self.width = width
        self.height = height

    def area(self):
        return self.width * self.height

    def describe(self):
        return f"Rectangle({self.width}x{self.height})"


class Triangle(Shape):
    def __init__(self, base, height):
        self.base = base
        self.height = height

    def area(self):
        return 0.5 * self.base * self.height

    def describe(self):
        return f"Triangle(b={self.base}, h={self.height})"


class AreaCalculatorGood:
    """GOOD: Works with ANY shape, no modification needed.

    This class is CLOSED for modification -- you never need
    to edit it.  But it's OPEN for extension -- just create
    a new Shape subclass and it works automatically.
    """

    def total_area(self, shapes):
        return sum(s.area() for s in shapes)

    def print_areas(self, shapes):
        for s in shapes:
            print(f"  {s.describe()}: area = {s.area():.2f}")
        print(f"  Total: {self.total_area(shapes):.2f}")


print("\nGOOD example (polymorphism, open for extension):")
shapes_good = [Circle(5), Rectangle(4, 6), Triangle(3, 8)]
calc_good = AreaCalculatorGood()
calc_good.print_areas(shapes_good)

# Adding a new shape requires ZERO changes to existing code:
print("\nAdding Pentagon -- no existing code modified:")


class Pentagon(Shape):
    """New shape added WITHOUT touching any existing code."""

    def __init__(self, side):
        self.side = side

    def area(self):
        # Area of regular pentagon: (sqrt(5(5+2*sqrt(5)))/4) * s^2
        return 1.72048 * self.side ** 2

    def describe(self):
        return f"Pentagon(s={self.side})"


shapes_good.append(Pentagon(5))
calc_good.print_areas(shapes_good)


# --- STRATEGY PATTERN: OCP in action ---
# The Strategy pattern is a natural application of OCP.
# Different strategies (algorithms) can be swapped without
# modifying the code that uses them.

class DiscountStrategy(ABC):
    """Abstract strategy for calculating discounts."""

    @abstractmethod
    def calculate(self, price):
        pass

    @abstractmethod
    def name(self):
        pass


class NoDiscount(DiscountStrategy):
    def calculate(self, price):
        return price

    def name(self):
        return "No discount"


class PercentageDiscount(DiscountStrategy):
    def __init__(self, percent):
        self.percent = percent

    def calculate(self, price):
        return price * (1 - self.percent / 100)

    def name(self):
        return f"{self.percent}% off"


class FixedDiscount(DiscountStrategy):
    def __init__(self, amount):
        self.amount = amount

    def calculate(self, price):
        return max(0, price - self.amount)

    def name(self):
        return f"${self.amount} off"


class BuyOneGetOneFree(DiscountStrategy):
    def calculate(self, price):
        return price / 2

    def name(self):
        return "Buy one get one free"


class ShoppingCart:
    """Uses a discount STRATEGY -- open for new discounts."""

    def __init__(self, strategy=None):
        self.items = []
        self.strategy = strategy or NoDiscount()

    def add(self, item, price):
        self.items.append({"item": item, "price": price})

    def total(self):
        raw = sum(i["price"] for i in self.items)
        return self.strategy.calculate(raw)

    def set_discount(self, strategy):
        self.strategy = strategy


print("\nStrategy pattern (OCP in action):")
cart = ShoppingCart()
cart.add("Laptop", 999.99)
cart.add("Mouse", 29.99)

strategies = [
    NoDiscount(),
    PercentageDiscount(10),
    PercentageDiscount(25),
    FixedDiscount(50),
    BuyOneGetOneFree(),
]

for strategy in strategies:
    cart.set_discount(strategy)
    print(f"  {strategy.name():30s} -> ${cart.total():.2f}")
print()


# =============================================================
# SECTION 3 — L: LISKOV SUBSTITUTION PRINCIPLE (LSP)
# =============================================================
# "Subclasses must be substitutable for their base classes."
#
# WHAT IT MEANS:
#   If your code works with a base class (e.g., Bird), it should
#   work with ANY subclass (e.g., Sparrow, Eagle) without breaking.
#   The subclass must honour the "contract" of the base class.
#
# REAL-WORLD ANALOGY:
#   You order a "vehicle" for transporting cargo.  If you get a
#   truck, great -- it carries cargo.  If you get a bicycle, the
#   "substitution" fails because a bicycle can't carry heavy cargo
#   even though it IS technically a vehicle.  The bicycle doesn't
#   honour the expected contract of "vehicle for cargo transport".
#
# HOW TO SPOT VIOLATIONS:
#   Ask: "Can I use the subclass EVERYWHERE the parent is used
#   WITHOUT breaking anything?"  If the answer is no, you have
#   an LSP violation.

print("=" * 60)
print("SECTION 3: Liskov Substitution Principle (LSP)")
print("=" * 60)


# --- BAD EXAMPLE: The Classic Rectangle/Square Problem ---
# Mathematically, a square IS a rectangle.  But in code,
# making Square inherit from Rectangle causes problems.

class RectangleBad:
    """A rectangle with independent width and height."""

    def __init__(self, width, height):
        self._width = width
        self._height = height

    @property
    def width(self):
        return self._width

    @width.setter
    def width(self, value):
        self._width = value

    @property
    def height(self):
        return self._height

    @height.setter
    def height(self, value):
        self._height = value

    def area(self):
        return self._width * self._height


class SquareBad(RectangleBad):
    """BAD: Square forces width == height.

    This BREAKS the contract of Rectangle!  A Rectangle user
    expects that setting width doesn't change height.  But
    Square overrides this expectation.
    """

    def __init__(self, side):
        super().__init__(side, side)

    @RectangleBad.width.setter
    def width(self, value):
        # Changing width ALSO changes height -- surprise!
        self._width = value
        self._height = value

    @RectangleBad.height.setter
    def height(self, value):
        # Changing height ALSO changes width -- surprise!
        self._width = value
        self._height = value


def test_rectangle(rect, label=""):
    """This function assumes Rectangle behaviour.

    It sets width=5, height=10, and expects area=50.
    If a Square is passed, this expectation BREAKS.
    """
    rect.width = 5
    rect.height = 10
    expected = 50
    actual = rect.area()
    status = "PASS" if actual == expected else "FAIL"
    print(f"  [{status}] {label}: "
          f"w={rect.width}, h={rect.height}, "
          f"area={actual} (expected {expected})")


print("\nBAD example (Square violates Rectangle contract):")
test_rectangle(RectangleBad(1, 1), "Rectangle")   # PASS: area=50
test_rectangle(SquareBad(1), "Square")             # FAIL: area=100!

# The Square breaks LSP because setting width=5 then height=10
# results in a 10x10 square (area=100), not a 5x10 rectangle.


# --- GOOD EXAMPLE: Proper hierarchy with abstract Shape ---
# Instead of Square inheriting from Rectangle, both inherit
# from a common abstract Shape.  Each implements area() correctly.

class ShapeLSP(ABC):
    """Abstract shape -- the proper base class.

    Both Rectangle and Square implement area() independently.
    No one inherits from the other, so no contract is broken.
    """

    @abstractmethod
    def area(self):
        pass


class RectangleGood(ShapeLSP):
    """Rectangle with independent width and height."""

    def __init__(self, width, height):
        self.width = width
        self.height = height

    def area(self):
        return self.width * self.height

    def __str__(self):
        return f"Rectangle({self.width}x{self.height})"


class SquareGood(ShapeLSP):
    """Square with a single side length.

    NOT a subclass of Rectangle -- they are siblings.
    Each implements area() correctly for its own geometry.
    """

    def __init__(self, side):
        self.side = side

    def area(self):
        return self.side * self.side

    def __str__(self):
        return f"Square({self.side})"


def print_areas(shapes):
    """Works with ANY ShapeLSP -- no surprises."""
    for s in shapes:
        print(f"  {s}: area = {s.area()}")


print("\nGOOD example (proper hierarchy, no LSP violation):")
good_shapes = [
    RectangleGood(5, 10),
    SquareGood(7),
    RectangleGood(3, 4),
    SquareGood(5),
]
print_areas(good_shapes)


# --- Another LSP Example: Birds ---

class BirdBad(ABC):
    """BAD base class: assumes all birds can fly."""

    @abstractmethod
    def fly(self):
        pass

    @abstractmethod
    def eat(self):
        pass


class SparrowBad(BirdBad):
    def fly(self):
        return "Sparrow flying high!"

    def eat(self):
        return "Sparrow eating seeds."


class PenguinBad(BirdBad):
    """BAD: Penguin can't fly but is forced to implement fly().

    This violates LSP because any code calling bird.fly()
    will get an error or nonsensical result for Penguin.
    """

    def fly(self):
        raise NotImplementedError("Penguins can't fly!")

    def eat(self):
        return "Penguin eating fish."


print("\nBAD bird example (Penguin forced to fly):")
birds_bad = [SparrowBad()]
for b in birds_bad:
    print(f"  {b.fly()}")

try:
    penguin = PenguinBad()
    penguin.fly()
except NotImplementedError as e:
    print(f"  LSP violation: {e}")


# GOOD: Separate flying birds from non-flying birds

class BirdGood(ABC):
    """Base class: only includes what ALL birds can do."""

    @abstractmethod
    def eat(self):
        pass


class FlyingBird(BirdGood):
    """Only birds that can fly inherit from this."""

    @abstractmethod
    def fly(self):
        pass


class SwimmingBird(BirdGood):
    """Only birds that can swim inherit from this."""

    @abstractmethod
    def swim(self):
        pass


class Sparrow(FlyingBird):
    def fly(self):
        return "Sparrow flying!"

    def eat(self):
        return "Sparrow eating seeds."


class Penguin(SwimmingBird):
    """Penguin is a SwimmingBird, not a FlyingBird.
    No LSP violation -- Penguin is never asked to fly.
    """

    def swim(self):
        return "Penguin swimming!"

    def eat(self):
        return "Penguin eating fish."


print("\nGOOD bird example (proper hierarchy):")
all_birds = [Sparrow(), Penguin()]
for b in all_birds:
    print(f"  {b.__class__.__name__}: {b.eat()}")

# Only flying birds are asked to fly:
flying_birds = [Sparrow()]
for b in flying_birds:
    print(f"  {b.__class__.__name__}: {b.fly()}")

# Only swimming birds are asked to swim:
swimming_birds = [Penguin()]
for b in swimming_birds:
    print(f"  {b.__class__.__name__}: {b.swim()}")
print()


# =============================================================
# SECTION 4 — I: INTERFACE SEGREGATION PRINCIPLE (ISP)
# =============================================================
# "Don't force classes to implement methods they don't use."
#
# WHAT IT MEANS:
#   Instead of one big interface with many methods, create
#   several small, focused interfaces.  Classes should only
#   implement the interfaces they actually need.
#
# REAL-WORLD ANALOGY:
#   A restaurant menu for vegans shouldn't have 50 meat dishes
#   they can never order.  Better to have separate menus:
#   a vegan menu, a meat menu, a dessert menu.  Each customer
#   gets ONLY the menu relevant to them.
#
# HOW TO SPOT VIOLATIONS:
#   If a class implements a method just to raise
#   NotImplementedError or pass, that's a sign the interface
#   is too big.  The class is being forced to implement
#   something it doesn't need.

print("=" * 60)
print("SECTION 4: Interface Segregation Principle (ISP)")
print("=" * 60)


# --- BAD EXAMPLE: One fat interface ---
# All workers must implement work(), eat(), AND sleep().
# But a Robot doesn't eat or sleep!

class WorkerBad(ABC):
    """BAD: One fat interface for all workers.

    Robots are forced to implement eat() and sleep() even
    though they don't eat or sleep.  This is wasteful and
    misleading.
    """

    @abstractmethod
    def work(self):
        pass

    @abstractmethod
    def eat(self):
        pass

    @abstractmethod
    def sleep(self):
        pass

    @abstractmethod
    def take_vacation(self):
        pass


class HumanWorkerBad(WorkerBad):
    def work(self):
        return "Human working..."

    def eat(self):
        return "Human eating lunch."

    def sleep(self):
        return "Human sleeping 8 hours."

    def take_vacation(self):
        return "Human on vacation!"


class RobotWorkerBad(WorkerBad):
    """BAD: Robot forced to implement eat/sleep/vacation."""

    def work(self):
        return "Robot working 24/7..."

    def eat(self):
        pass  # Robots don't eat!  But forced to implement.

    def sleep(self):
        pass  # Robots don't sleep!  But forced to implement.

    def take_vacation(self):
        pass  # Robots don't vacation!  But forced to implement.


print("\nBAD example (fat interface):")
human_bad = HumanWorkerBad()
robot_bad = RobotWorkerBad()
print(f"  Human: {human_bad.work()}")
print(f"  Robot: {robot_bad.work()}")
print(f"  Robot eat: {robot_bad.eat()}")  # None -- meaningless!


# --- GOOD EXAMPLE: Small, focused interfaces ---
# Split into Workable, Feedable, Sleepable, Vacationable.
# Each class implements ONLY what it needs.

class Workable(ABC):
    """Interface: things that can work."""

    @abstractmethod
    def work(self):
        pass


class Feedable(ABC):
    """Interface: things that need to eat."""

    @abstractmethod
    def eat(self):
        pass


class Sleepable(ABC):
    """Interface: things that need to sleep."""

    @abstractmethod
    def sleep(self):
        pass


class Vacationable(ABC):
    """Interface: things that can take vacation."""

    @abstractmethod
    def take_vacation(self):
        pass


class HumanWorker(Workable, Feedable, Sleepable, Vacationable):
    """Human implements ALL interfaces -- it needs them all."""

    def __init__(self, name):
        self.name = name

    def work(self):
        return f"{self.name} working on tasks..."

    def eat(self):
        return f"{self.name} eating lunch."

    def sleep(self):
        return f"{self.name} sleeping 8 hours."

    def take_vacation(self):
        return f"{self.name} on vacation!"


class RobotWorker(Workable):
    """Robot only implements Workable -- that's all it needs.

    No meaningless eat() or sleep() methods!
    """

    def __init__(self, model):
        self.model = model

    def work(self):
        return f"Robot {self.model} working 24/7..."


class Intern(Workable, Feedable):
    """Intern works and eats, but no vacation yet."""

    def __init__(self, name):
        self.name = name

    def work(self):
        return f"Intern {self.name} learning and working..."

    def eat(self):
        return f"Intern {self.name} eating free snacks."


print("\nGOOD example (segregated interfaces):")
workers = [
    HumanWorker("Alice"),
    RobotWorker("RX-7"),
    Intern("Charlie"),
]

# All workers can work (Workable interface):
for w in workers:
    print(f"  {w.work()}")

# Only feedable workers eat:
print("\n  Who can eat?")
for w in workers:
    if isinstance(w, Feedable):
        print(f"    {w.eat()}")

# Only vacationable workers take vacation:
print("\n  Who can take vacation?")
for w in workers:
    if isinstance(w, Vacationable):
        print(f"    {w.take_vacation()}")


# --- Practical ISP Example: Document Operations ---

class Printable(ABC):
    """Interface: things that can be printed."""

    @abstractmethod
    def print_document(self):
        pass


class Saveable(ABC):
    """Interface: things that can be saved."""

    @abstractmethod
    def save(self):
        pass


class Deletable(ABC):
    """Interface: things that can be deleted."""

    @abstractmethod
    def delete(self):
        pass


class Shareable(ABC):
    """Interface: things that can be shared."""

    @abstractmethod
    def share(self, recipient):
        pass


class FullDocument(Printable, Saveable, Deletable, Shareable):
    """A full document supports all operations."""

    def __init__(self, title, content):
        self.title = title
        self.content = content

    def print_document(self):
        return f"Printing: {self.title}"

    def save(self):
        return f"Saving: {self.title}"

    def delete(self):
        return f"Deleting: {self.title}"

    def share(self, recipient):
        return f"Sharing {self.title} with {recipient}"


class ReadOnlyDocument(Printable):
    """A read-only document can only be printed.

    It doesn't implement save, delete, or share because
    those operations don't apply to read-only documents.
    ISP says that's perfectly fine!
    """

    def __init__(self, title, content):
        self.title = title
        self.content = content

    def print_document(self):
        return f"Printing (read-only): {self.title}"


print("\n\nPractical ISP (document operations):")
full_doc = FullDocument("Report.pdf", "Annual report content")
readonly_doc = ReadOnlyDocument("License.txt", "MIT License")

print(f"  {full_doc.print_document()}")
print(f"  {full_doc.save()}")
print(f"  {full_doc.share('Bob')}")
print(f"  {readonly_doc.print_document()}")
# readonly_doc.save()  # Would be AttributeError -- good!
print()


# =============================================================
# SECTION 5 — D: DEPENDENCY INVERSION PRINCIPLE (DIP)
# =============================================================
# "Depend on abstractions, not on concrete implementations."
#
# WHAT IT MEANS:
#   High-level modules (business logic) should NOT depend on
#   low-level modules (implementation details).  Both should
#   depend on abstractions (interfaces/ABCs).
#
# REAL-WORLD ANALOGY:
#   Your lamp depends on "electricity" (an abstraction), not on
#   "the coal power plant on 5th Street" (a concrete implementation).
#   You can switch from coal to solar to wind power without
#   rewiring your lamp.  The lamp depends on the ABSTRACTION
#   (electricity from a socket), not the CONCRETE source.
#
# HOW TO SPOT VIOLATIONS:
#   If a class directly creates (instantiates) its dependencies
#   inside its own methods, it's tightly coupled.  You can't
#   easily swap those dependencies for testing or replacement.
#
# THE FIX:
#   "Dependency injection" -- pass dependencies IN through the
#   constructor (or method parameters) instead of creating them
#   inside the class.

print("=" * 60)
print("SECTION 5: Dependency Inversion Principle (DIP)")
print("=" * 60)


# --- BAD EXAMPLE: Hard-coded dependencies ---
# NotificationService directly creates EmailSender.
# Can't switch to SMS or push notifications without rewriting.

class EmailSenderBad:
    """Concrete email sender."""

    def send(self, to, message):
        print(f"  [BAD] Email to {to}: {message}")


class NotificationServiceBad:
    """BAD: Directly depends on EmailSenderBad.

    This class CREATES its own dependency.  If you want to
    switch to SMS, you'd have to MODIFY this class.
    That violates both DIP and OCP.
    """

    def __init__(self):
        self.sender = EmailSenderBad()  # Hard-coded dependency!

    def notify(self, user, message):
        self.sender.send(user, message)


print("\nBAD example (hard-coded dependency):")
notifier_bad = NotificationServiceBad()
notifier_bad.notify("alice@example.com", "Your order shipped!")
# Can't easily test this -- it ALWAYS sends a real email.
# Can't switch to SMS -- EmailSenderBad is hard-coded.


# --- GOOD EXAMPLE: Depend on abstraction, inject dependency ---

class MessageSender(ABC):
    """Abstraction: anything that can send a message.

    This is the "electricity socket" -- any sender that
    implements this interface can be plugged in.
    """

    @abstractmethod
    def send(self, to, message):
        pass


class EmailSender(MessageSender):
    """Concrete: sends via email."""

    def send(self, to, message):
        print(f"  [GOOD] Email to {to}: {message}")


class SmsSender(MessageSender):
    """Concrete: sends via SMS."""

    def send(self, to, message):
        print(f"  [GOOD] SMS to {to}: {message}")


class PushNotificationSender(MessageSender):
    """Concrete: sends via push notification."""

    def send(self, to, message):
        print(f"  [GOOD] Push to {to}: {message}")


class SlackSender(MessageSender):
    """Concrete: sends via Slack."""

    def send(self, to, message):
        print(f"  [GOOD] Slack to #{to}: {message}")


class NotificationService:
    """GOOD: Depends on abstraction (MessageSender), not concrete.

    The sender is INJECTED through the constructor.  You can
    pass ANY MessageSender implementation -- email, SMS, push,
    Slack, or even a mock for testing.

    This class will NEVER need to change when you add a new
    sender type.  That's the power of DIP + OCP together.
    """

    def __init__(self, sender: MessageSender):
        self.sender = sender   # Dependency INJECTED, not created

    def notify(self, user, message):
        self.sender.send(user, message)


print("\nGOOD example (dependency injection):")
# Same NotificationService, different senders:
for sender in [EmailSender(), SmsSender(),
               PushNotificationSender(), SlackSender()]:
    service = NotificationService(sender)
    service.notify("alice", "Your order shipped!")


# --- Multi-sender: composing senders ---
# Because we depend on abstractions, we can compose them!

class MultiSender(MessageSender):
    """Sends via MULTIPLE channels at once.

    This is possible because we depend on the MessageSender
    abstraction.  We can compose any number of senders.
    """

    def __init__(self, senders):
        self.senders = senders

    def send(self, to, message):
        for sender in self.senders:
            sender.send(to, message)


print("\nMulti-sender (composing abstractions):")
multi = MultiSender([EmailSender(), PushNotificationSender()])
service = NotificationService(multi)
service.notify("bob", "Critical alert!")


# --- Practical DIP Example: Payment Processing ---

class PaymentGateway(ABC):
    """Abstraction for payment processing."""

    @abstractmethod
    def charge(self, amount, currency="USD"):
        pass

    @abstractmethod
    def refund(self, transaction_id, amount):
        pass


class StripeGateway(PaymentGateway):
    def charge(self, amount, currency="USD"):
        txn_id = f"stripe_{id(self)}"
        print(f"  Stripe: Charged ${amount:.2f} {currency}")
        return txn_id

    def refund(self, transaction_id, amount):
        print(f"  Stripe: Refunded ${amount:.2f} "
              f"for {transaction_id}")


class PayPalGateway(PaymentGateway):
    def charge(self, amount, currency="USD"):
        txn_id = f"paypal_{id(self)}"
        print(f"  PayPal: Charged ${amount:.2f} {currency}")
        return txn_id

    def refund(self, transaction_id, amount):
        print(f"  PayPal: Refunded ${amount:.2f} "
              f"for {transaction_id}")


class OrderProcessor:
    """High-level module that depends on PaymentGateway abstraction.

    Doesn't know or care whether we use Stripe, PayPal,
    or any other gateway.  Swap them freely!
    """

    def __init__(self, payment_gateway: PaymentGateway):
        self.gateway = payment_gateway

    def process_order(self, items, total):
        print(f"  Processing order: {len(items)} items, "
              f"${total:.2f}")
        txn_id = self.gateway.charge(total)
        print(f"  Transaction ID: {txn_id}")
        return txn_id

    def cancel_order(self, txn_id, amount):
        self.gateway.refund(txn_id, amount)


print("\nPractical DIP (payment processing):")
# Easy to switch payment providers:
print("  Using Stripe:")
processor = OrderProcessor(StripeGateway())
txn = processor.process_order(["Book", "Pen"], 24.99)

print("  Using PayPal:")
processor = OrderProcessor(PayPalGateway())
txn = processor.process_order(["Laptop"], 999.99)
processor.cancel_order(txn, 999.99)
print()


# =============================================================
# SECTION 6 — SOLID IN PRACTICE: COMPLETE REFACTORING EXAMPLE
# =============================================================
# Let's take a badly designed system and apply ALL 5 SOLID
# principles step by step.
#
# SCENARIO: An online store system that:
#   - Manages products
#   - Calculates prices with discounts
#   - Sends notifications
#   - Generates reports
#   - Processes payments

print("=" * 60)
print("SECTION 6: SOLID in Practice — Before vs After")
print("=" * 60)


# ╔══════════════════════════════════════════════════════════╗
# ║  BEFORE: Everything in one monolithic class              ║
# ╚══════════════════════════════════════════════════════════╝

class OnlineStoreBad:
    """BAD: Violates ALL five SOLID principles.

    SRP violation: handles products, pricing, notifications,
                   reports, and payments.
    OCP violation: adding a new discount type means editing
                   calculate_price().
    LSP violation: (less visible here, but the tight coupling
                   makes substitution impossible)
    ISP violation: everything is in one "interface" -- you can't
                   use just the pricing logic without the rest.
    DIP violation: directly creates and uses concrete senders
                   and payment logic.
    """

    def __init__(self):
        self.products = []
        self.orders = []

    def add_product(self, name, price):
        self.products.append({"name": name, "price": price})

    def calculate_price(self, product_name, discount_type):
        product = None
        for p in self.products:
            if p["name"] == product_name:
                product = p
                break
        if not product:
            return 0

        price = product["price"]
        # OCP violation: if/elif for each discount type
        if discount_type == "none":
            return price
        elif discount_type == "ten_percent":
            return price * 0.9
        elif discount_type == "twenty_percent":
            return price * 0.8
        elif discount_type == "fixed_5":
            return price - 5
        # Adding a new discount = editing this method!
        return price

    def send_notification(self, email, message):
        # DIP violation: hard-coded to email
        print(f"  [BEFORE] Email to {email}: {message}")

    def generate_report(self):
        print(f"  [BEFORE] Report: {len(self.products)} products")


print("\nBEFORE refactoring (monolithic class):")
store_bad = OnlineStoreBad()
store_bad.add_product("Laptop", 999.99)
store_bad.add_product("Mouse", 29.99)
price = store_bad.calculate_price("Laptop", "ten_percent")
print(f"  Laptop with 10% off: ${price:.2f}")
store_bad.send_notification("user@test.com", "Order placed!")
store_bad.generate_report()


# ╔══════════════════════════════════════════════════════════╗
# ║  AFTER: Applying ALL 5 SOLID principles                  ║
# ╚══════════════════════════════════════════════════════════╝

# --- SRP: Each class has one responsibility ---

class ProductCatalog:
    """SRP: Manages product data only."""

    def __init__(self):
        self._products = {}

    def add(self, name, price):
        self._products[name] = {"name": name, "price": price}

    def get(self, name):
        return self._products.get(name)

    def get_all(self):
        return list(self._products.values())


# --- OCP: Discount strategies (open for extension) ---

class Discount(ABC):
    """OCP: Abstract discount strategy."""

    @abstractmethod
    def apply(self, price):
        pass

    @abstractmethod
    def description(self):
        pass


class NoDiscountFinal(Discount):
    def apply(self, price):
        return price

    def description(self):
        return "No discount"


class PercentageDiscountFinal(Discount):
    def __init__(self, percent):
        self.percent = percent

    def apply(self, price):
        return price * (1 - self.percent / 100)

    def description(self):
        return f"{self.percent}% off"


class FixedDiscountFinal(Discount):
    def __init__(self, amount):
        self.amount = amount

    def apply(self, price):
        return max(0, price - self.amount)

    def description(self):
        return f"${self.amount} off"


class PricingService:
    """SRP + OCP: Calculates prices using discount strategies.

    New discount types = new Discount subclass, no changes here.
    """

    def calculate(self, product, discount):
        original = product["price"]
        final = discount.apply(original)
        return round(final, 2)


# --- DIP: Notification depends on abstraction ---

class Notifier(ABC):
    """DIP: Abstraction for notifications."""

    @abstractmethod
    def send(self, recipient, message):
        pass


class EmailNotifier(Notifier):
    def send(self, recipient, message):
        print(f"  [AFTER] Email to {recipient}: {message}")


class SmsNotifier(Notifier):
    def send(self, recipient, message):
        print(f"  [AFTER] SMS to {recipient}: {message}")


# --- SRP: Report generation is its own service ---

class ReportGenerator:
    """SRP: Only generates reports."""

    def __init__(self, catalog):
        self.catalog = catalog

    def product_summary(self):
        products = self.catalog.get_all()
        print(f"  [AFTER] Report: {len(products)} products")
        for p in products:
            print(f"    - {p['name']}: ${p['price']:.2f}")


# --- Orchestrator: ties everything together ---

class OnlineStoreGood:
    """AFTER: Clean, SOLID design.

    SRP: Delegates to specialists (catalog, pricing, notifier, report).
    OCP: New discounts = new Discount subclass.
    LSP: Any Notifier subclass works (email, SMS, push...).
    ISP: Each service has a focused interface.
    DIP: Depends on abstractions (Discount, Notifier), not concretes.
    """

    def __init__(self, catalog, pricing, notifier, reporter):
        self.catalog = catalog
        self.pricing = pricing
        self.notifier = notifier
        self.reporter = reporter

    def add_product(self, name, price):
        self.catalog.add(name, price)

    def get_price(self, product_name, discount):
        product = self.catalog.get(product_name)
        if not product:
            raise ValueError(f"Product not found: {product_name}")
        return self.pricing.calculate(product, discount)

    def place_order(self, product_name, discount, customer):
        price = self.get_price(product_name, discount)
        self.notifier.send(
            customer,
            f"Order placed: {product_name} at ${price:.2f}"
        )
        return price

    def report(self):
        self.reporter.product_summary()


print("\nAFTER refactoring (SOLID design):")

# Assemble the system with injected dependencies:
catalog = ProductCatalog()
pricing = PricingService()
notifier = EmailNotifier()       # Easy to swap to SmsNotifier!
reporter = ReportGenerator(catalog)

store_good = OnlineStoreGood(catalog, pricing, notifier, reporter)
store_good.add_product("Laptop", 999.99)
store_good.add_product("Mouse", 29.99)

# Use different discounts without modifying any existing code:
discounts = [
    NoDiscountFinal(),
    PercentageDiscountFinal(10),
    PercentageDiscountFinal(25),
    FixedDiscountFinal(50),
]

print("  Laptop prices with different discounts:")
for d in discounts:
    price = store_good.get_price("Laptop", d)
    print(f"    {d.description():20s} -> ${price:.2f}")

# Place an order (notification sent automatically):
store_good.place_order(
    "Laptop", PercentageDiscountFinal(15), "alice@example.com"
)

# Switch to SMS notification -- just inject a different notifier:
store_good.notifier = SmsNotifier()
store_good.place_order(
    "Mouse", NoDiscountFinal(), "+1-555-1234"
)

store_good.report()

print("\n" + "=" * 60)
print("SUMMARY: SOLID Principles")
print("=" * 60)
print("""
  S - Single Responsibility: One class, one job.
  O - Open/Closed: Add new features without editing old code.
  L - Liskov Substitution: Subclasses must honour parent contracts.
  I - Interface Segregation: Small, focused interfaces.
  D - Dependency Inversion: Depend on abstractions, not concretes.

  These principles work TOGETHER.  Applying one often makes
  it easier to apply the others.  Start with SRP (easiest to
  understand) and gradually incorporate the rest.
""")


# =============================================================
#  EXERCISES
# =============================================================
"""
EXERCISE 1 - SRP Refactoring: Student Management
-------------------------------------------------
You are given this BAD class that violates SRP:

    class StudentSystem:
        def add_student(self, name, grades): ...
        def calculate_gpa(self, student): ...
        def send_grade_email(self, student): ...
        def save_to_file(self, filename): ...
        def generate_transcript(self, student): ...
        def check_eligibility_for_honors(self, student): ...

Refactor into separate classes:
  - StudentRepository: stores and retrieves students
  - GradeCalculator: computes GPA, checks honors eligibility
  - TranscriptGenerator: generates transcript documents
  - EmailService: sends grade notifications
  - FileExporter: saves data to files

Create the UserManager-style orchestrator that ties them together.
Demonstrate adding 5 students, computing GPAs, generating a
transcript, and sending email notifications.


EXERCISE 2 - OCP: Payment Processing System
--------------------------------------------
Create a payment processing system following OCP:

  1. Abstract PaymentMethod with process(amount) and refund(amount)
  2. Implement: CreditCard, DebitCard, BankTransfer, CryptoPayment
  3. Create PaymentProcessor that works with ANY PaymentMethod
  4. Add a FeeCalculator strategy:
     - FlatFee(amount)
     - PercentageFee(percent)
     - TieredFee(brackets) -- different rates for different amounts
  5. Show that adding a new payment method (e.g., ApplePay)
     requires ZERO changes to PaymentProcessor

Process 5 different payments with different methods and fees.


EXERCISE 3 - LSP: Vehicle Rental System
-----------------------------------------
Design a vehicle rental system that respects LSP:

  1. Create proper abstractions:
     - Vehicle(ABC) with start(), stop()
     - Refuelable(ABC) with refuel(amount)
     - Rechargeable(ABC) with recharge(hours)
     - Towable(ABC) with tow(destination)
  2. Implement:
     - Car(Vehicle, Refuelable)
     - ElectricCar(Vehicle, Rechargeable)
     - Truck(Vehicle, Refuelable, Towable)
     - Bicycle(Vehicle) -- no fuel, no towing
  3. Create RentalService with:
     - rent(vehicle, customer) -- works with ANY Vehicle
     - refuel_fleet(vehicles) -- only refuels Refuelable ones
     - No isinstance checks that break substitutability!

Demonstrate renting 4 different vehicle types, refueling
only the ones that need it, and showing that Bicycle works
correctly without any forced fuel/charge methods.


EXERCISE 4 - ISP + DIP: Logging Framework
------------------------------------------
Build a logging framework following ISP and DIP:

  1. Create small interfaces (ABCs):
     - Writable: write(message)
     - Filterable: should_log(level) -> bool
     - Formattable: format(level, message, timestamp) -> str
  2. Implement concrete classes:
     - ConsoleWriter, FileWriter(filename), HttpWriter(url)
     - LevelFilter(min_level): filters by DEBUG/INFO/WARN/ERROR
     - JsonFormatter, PlainFormatter, ColoredFormatter
  3. Create Logger that depends on these ABSTRACTIONS:
     Logger(writer: Writable, filter: Filterable, formatter: Formattable)
  4. Demonstrate swapping components:
     - Console logger with plain text
     - File logger with JSON format
     - HTTP logger that only logs errors

Show that adding a new writer (e.g., DatabaseWriter) requires
ZERO changes to Logger.


EXERCISE 5 - All SOLID: E-Commerce System
------------------------------------------
Build a mini e-commerce system applying ALL 5 SOLID principles:

  1. SRP: Separate classes for:
     - Inventory (product management)
     - Cart (shopping cart logic)
     - PricingEngine (discounts and tax)
     - OrderService (order processing)
     - NotificationService (customer notifications)

  2. OCP: Extensible discount system:
     - PercentageDiscount, BundleDiscount, LoyaltyDiscount
     - Adding a new discount type requires no changes

  3. LSP: Proper product hierarchy:
     - PhysicalProduct (has weight, shipping)
     - DigitalProduct (has download link, no shipping)
     - SubscriptionProduct (has renewal date)
     - All work with Cart and PricingEngine without issues

  4. ISP: Focused interfaces:
     - Purchasable(ABC): can be added to cart
     - Shippable(ABC): has shipping info
     - Downloadable(ABC): has download link
     - Renewable(ABC): has renewal logic

  5. DIP: All services depend on abstractions:
     - OrderService depends on PaymentGateway (abstract)
     - NotificationService depends on MessageSender (abstract)
     - PricingEngine depends on DiscountStrategy (abstract)

Demonstrate: add products to cart, apply discount, process
payment, send notification -- all with swappable components.
"""
