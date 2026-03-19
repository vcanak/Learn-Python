"""
=============================================================
  TOPIC 1 — CLASSES & OBJECTS  (Siniflar ve Nesneler)
=============================================================
Everything in Python is an object.  A *class* is a blueprint
that describes:
  - what data an object holds   -> attributes
  - what an object can do       -> methods

Think of a class as a cookie cutter and objects as the cookies.
The cookie cutter (class) defines the shape, but each cookie
(object) is a separate, individual item you can decorate
differently.

Key vocabulary
--------------
class       : The blueprint / template.  You write it once.
object      : A concrete instance created from a class.
              You can create many objects from one class.
instance    : Same as object (used interchangeably).
attribute   : A variable that belongs to an object (or class).
              Think of it like a property — a dog's name, age, etc.
method      : A function that belongs to a class.
              Think of it as an action — a dog can bark, sit, etc.
__init__    : The *constructor* — a special method that runs
              AUTOMATICALLY when you create a new object.
              You never call __init__ yourself.
self        : A reference to the current instance.  Every method
              receives it as its first parameter so that the
              method knows WHICH object it is working on.
"""


# =============================================================
# 1 - Defining a Simple Class
# =============================================================
# Let's create our very first class.  We'll model a Dog.
# The 'class' keyword starts the definition, followed by the
# class name (usually in CamelCase).

class Dog:
    """A simple Dog class — our first blueprint.

    When we write Dog("Buddy", "Labrador", 3), Python:
      1. Creates a brand-new empty Dog object in memory.
      2. Calls __init__(self, "Buddy", "Labrador", 3).
      3. Inside __init__, 'self' IS that new object.
         self.name = "Buddy" stores "Buddy" inside the object.
      4. Returns the finished object to us.
    """

    # The constructor (__init__) initialises each new Dog object.
    # 'self' refers to the specific dog being created.
    def __init__(self, name, breed, age):
        # These are INSTANCE ATTRIBUTES — each dog has its own copy.
        self.name = name      # store the name inside this dog
        self.breed = breed    # store the breed inside this dog
        self.age = age        # store the age inside this dog

    # A regular method — describes a behaviour/action.
    # 'self' is always the first parameter so Python knows
    # WHICH dog is barking.
    def bark(self):
        return f"{self.name} says: Woof! Woof!"

    def description(self):
        return f"{self.name} is a {self.age}-year-old {self.breed}."


# Creating objects (instances) from the Dog class.
# Each call to Dog(...) creates a SEPARATE object in memory.
dog1 = Dog("Buddy", "Golden Retriever", 3)
dog2 = Dog("Rex", "German Shepherd", 5)

# Calling methods on our objects:
print(dog1.bark())            # Buddy says: Woof! Woof!
print(dog2.description())     # Rex is a 5-year-old German Shepherd.

# You can also access attributes directly with dot notation:
print(dog1.name)              # Buddy
print()


# =============================================================
# 2 - Class vs Instance Attributes
# =============================================================
# CLASS attributes are defined directly in the class body
# (outside __init__).  They are SHARED by ALL instances.
#
# INSTANCE attributes are defined inside __init__ using self.
# They are UNIQUE to each object — changing one doesn't affect others.

class Cat:
    # CLASS attribute — defined once, shared by every cat.
    # All cats belong to the same species.
    species = "Felis catus"

    def __init__(self, name, color):
        # INSTANCE attributes — each cat gets its own name & color.
        self.name = name
        self.color = color


cat1 = Cat("Whiskers", "orange")
cat2 = Cat("Shadow", "black")

# Both cats share the same class attribute 'species':
print(f"{cat1.name} is a {cat1.species}")   # Whiskers is a Felis catus
print(f"{cat2.name} is a {cat2.species}")   # Shadow is a Felis catus

# You can override a class attribute on ONE specific instance.
# This creates a NEW instance attribute that "shadows" the class one:
cat1.species = "House Cat"
print(cat1.species)   # House Cat  (only cat1 changed)
print(cat2.species)   # Felis catus (cat2 still uses the class attr)
print()


# =============================================================
# 3 - Multiple Methods
# =============================================================
# A class can have as many methods as you need.
# Methods can modify the object's internal state (attributes).

class BankAccount:
    """A basic bank account with deposit / withdraw / balance.

    Notice how every method uses 'self' to access and modify
    the account's own balance — that's how the object keeps
    track of its state.
    """

    def __init__(self, owner, balance=0):
        # balance=0 means: if no balance is given, start at 0.
        self.owner = owner
        self.balance = balance

    def deposit(self, amount):
        """Add money to the account."""
        if amount > 0:
            self.balance += amount
            return (f"Deposited ${amount:.2f}. "
                    f"New balance: ${self.balance:.2f}")
        return "Deposit amount must be positive."

    def withdraw(self, amount):
        """Remove money — but only if we have enough."""
        if amount > self.balance:
            return "Insufficient funds!"
        if amount <= 0:
            return "Withdrawal amount must be positive."
        self.balance -= amount
        return (f"Withdrew ${amount:.2f}. "
                f"New balance: ${self.balance:.2f}")

    def get_balance(self):
        """Return a formatted balance string."""
        return f"{self.owner}'s balance: ${self.balance:.2f}"


acc = BankAccount("Alice", 1000)
print(acc.deposit(500))       # Deposited $500.00. New balance: $1500.00
print(acc.withdraw(200))      # Withdrew $200.00. New balance: $1300.00
print(acc.get_balance())      # Alice's balance: $1300.00
print(acc.withdraw(5000))     # Insufficient funds!
print()


# =============================================================
# 4 - Objects Interacting with Other Objects
# =============================================================
# Methods can take OTHER objects as parameters.
# Here, a Player can attack() another Player.

class Player:
    """A game player with health points.

    This example shows that objects can interact:
    one player's method receives another player as an argument
    and modifies that player's state (health).
    """

    def __init__(self, name, health=100):
        self.name = name
        self.health = health
        self.alive = True

    def take_damage(self, amount):
        """Reduce health.  If it drops to 0, the player dies."""
        self.health -= amount
        if self.health <= 0:
            self.health = 0
            self.alive = False
            print(f"  {self.name} has been defeated!")
        else:
            print(f"  {self.name} takes {amount} damage -> HP: {self.health}")

    def attack(self, other, damage):
        """Attack another Player object.

        'other' is a different Player instance.
        We call other.take_damage() to hurt them.
        """
        print(f"  {self.name} attacks {other.name} for {damage} damage!")
        other.take_damage(damage)


hero = Player("Hero", 100)
monster = Player("Dragon", 50)

hero.attack(monster, 30)   # Hero attacks Dragon for 30 damage!
monster.attack(hero, 25)   # Dragon attacks Hero for 25 damage!
hero.attack(monster, 30)   # Dragon defeated! (health drops to 0)
print()


# =============================================================
# 5 - The __str__ and __repr__ Methods (sneak peek)
# =============================================================
# By default, printing an object shows something ugly like
# <__main__.Book object at 0x1049f...>.
# We can fix this by defining TWO special methods:
#
# __str__  -> called by print() and str()
#             Should be HUMAN-READABLE (for the end user).
# __repr__ -> called in the console/debugger and repr()
#             Should be UNAMBIGUOUS (for the developer).

class Book:
    def __init__(self, title, author, pages):
        self.title = title
        self.author = author
        self.pages = pages

    def __str__(self):
        """Human-friendly string — what a user would see."""
        return f"'{self.title}' by {self.author} ({self.pages} pages)"

    def __repr__(self):
        """Developer-friendly string — could recreate the object."""
        return f"Book('{self.title}', '{self.author}', {self.pages})"


book = Book("1984", "George Orwell", 328)
print(book)        # '1984' by George Orwell (328 pages)   <- __str__
print(repr(book))  # Book('1984', 'George Orwell', 328)    <- __repr__
print()


# =============================================================
# 6 - type() and isinstance()
# =============================================================
# type(obj) tells you EXACTLY which class created the object.
# isinstance(obj, ClassName) returns True/False — it also
# checks parent classes (we'll learn about that in inheritance).

print(type(dog1))                    # <class '__main__.Dog'>
print(isinstance(dog1, Dog))         # True
print(isinstance(cat1, Dog))         # False
print(isinstance("hello", str))      # True — built-in types are classes too!
print()


# =============================================================
#  EXERCISES
# =============================================================
"""
EXERCISE 1 - Student Class
---------------------------
Create a class `Student` with:
  - attributes: name, student_id, grades (a list)
  - method add_grade(grade) -- appends a grade to the list
  - method average() -- returns the average of all grades
  - method status() -- returns "Passing" if average >= 60,
                       else "Failing"

Test:
  s = Student("Ali", "S1001")
  s.add_grade(85)
  s.add_grade(70)
  s.add_grade(90)
  print(s.average())  # 81.67
  print(s.status())   # Passing


EXERCISE 2 - Rectangle Class
-----------------------------
Create a class `Rectangle` with:
  - attributes: width, height
  - method area() -> returns width * height
  - method perimeter() -> returns 2 * (width + height)
  - method is_square() -> returns True if width == height
  - __str__ that returns "Rectangle(width x height)"


EXERCISE 3 - Library System
----------------------------
Create TWO classes:
  a) Book  -> title, author, is_available (default True)
  b) Library -> name, books (list)
     - add_book(book)
     - find_book(title) -> returns the Book or None
     - borrow_book(title) -> sets is_available=False if available
     - return_book(title) -> sets is_available=True
     - available_books() -> returns list of available book titles


EXERCISE 4 - Counter Class
---------------------------
Create a class `Counter` with:
  - attribute: count (starts at 0)
  - method increment() -> adds 1
  - method decrement() -> subtracts 1 (min 0)
  - method reset() -> sets count to 0
  - __str__ -> returns "Counter(count)"


EXERCISE 5 - Temperature Converter
-----------------------------------
Create a class `Temperature` with:
  - attribute: celsius
  - method to_fahrenheit() -> returns (celsius * 9/5) + 32
  - method to_kelvin() -> returns celsius + 273.15
  - class method from_fahrenheit(f) that creates a Temperature
    from a Fahrenheit value
  - __str__ -> "Temperature(XX.X C)"
"""
