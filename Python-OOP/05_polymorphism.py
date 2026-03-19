"""
=============================================================
  TOPIC 5 — POLYMORPHISM  (Cok Bicimlilik)
=============================================================
"Poly" = many, "morph" = form.
Same interface, different behaviour depending on the object.

REAL-WORLD ANALOGY:
  Think of a universal remote control.  The "power" button
  works on a TV, a speaker, and an air conditioner.  Each
  device responds DIFFERENTLY to the same command.  That's
  polymorphism: one interface ("power"), many forms (TV turns
  on screen, speaker plays sound, AC starts cooling).

Types of polymorphism in Python:
  1. Method Overriding  -- child replaces parent's method
  2. Duck Typing        -- "if it walks like a duck..."
  3. Operator Overloading -- custom +, -, ==, <, etc.
  4. Method Overloading  -- default args / *args (Python style)

Polymorphism is what makes code flexible and extensible.
You can write functions that work with ANY object that has
the right methods -- without caring about its exact class.
"""

import math


# =============================================================
# 1 - Method Overriding (most common form)
# =============================================================
# The parent defines a method.  Each child OVERRIDES it with
# its own version.  When you call the method, the CHILD's
# version runs -- Python automatically picks the right one
# based on the object's actual type.

class Shape:
    """Base class -- defines the interface (area method)."""

    def area(self):
        raise NotImplementedError("Subclasses must implement area()")

    def description(self):
        """Uses area() -- which version runs depends on the object!

        If 'self' is a Rectangle, self.area() calls Rectangle.area().
        If 'self' is a Circle, self.area() calls Circle.area().
        This is polymorphism in action.
        """
        return f"{self.__class__.__name__} with area {self.area():.2f}"


class Rectangle(Shape):
    def __init__(self, width, height):
        self.width = width
        self.height = height

    def area(self):
        """Rectangle's own version of area()."""
        return self.width * self.height


class Circle(Shape):
    def __init__(self, radius):
        self.radius = radius

    def area(self):
        """Circle's own version of area()."""
        return math.pi * self.radius ** 2


class Triangle(Shape):
    def __init__(self, base, height):
        self.base = base
        self.height = height

    def area(self):
        """Triangle's own version of area()."""
        return 0.5 * self.base * self.height


# POLYMORPHISM IN ACTION: ONE function handles MANY shape types.
# print_areas doesn't know or care whether it gets Rectangles,
# Circles, or Triangles -- it just calls description(), and
# each shape responds with its own behaviour.
def print_areas(shapes):
    """Works with ANY object that has a description() method."""
    for shape in shapes:
        print(f"  {shape.description()}")


shapes = [Rectangle(5, 3), Circle(4), Triangle(6, 8)]
print("All shapes:")
print_areas(shapes)
# Rectangle with area 15.00
# Circle with area 50.27
# Triangle with area 24.00
print()


# =============================================================
# 2 - Duck Typing
# =============================================================
# "If it walks like a duck and quacks like a duck, it IS a duck."
#
# Python doesn't check the TYPE of an object -- it checks if
# the METHOD EXISTS.  If an object has speak(), you can call it,
# regardless of whether it's a Dog, Cat, Robot, or anything else.
#
# This is different from languages like Java where you need
# explicit interfaces.  Python is more flexible: any object
# with the right methods will work.

class Dog:
    def speak(self):
        return "Woof!"


class Cat:
    def speak(self):
        return "Meow!"


class Robot:
    def speak(self):
        return "Beep boop!"


class Rock:
    pass   # no speak() method


def make_them_speak(things):
    """This function doesn't care about class types.
    It only cares: does the object have a speak() method?

    hasattr(thing, 'speak') checks if the method exists
    at runtime -- no type declarations needed.
    """
    for thing in things:
        if hasattr(thing, 'speak'):
            print(f"  {thing.__class__.__name__}: {thing.speak()}")
        else:
            print(f"  {thing.__class__.__name__}: ... (can't speak)")


print("Duck typing demo:")
make_them_speak([Dog(), Cat(), Robot(), Rock()])
print()


# =============================================================
# 3 - Operator Overloading
# =============================================================
# Python lets you define what +, -, *, ==, <, etc. mean
# for YOUR custom objects by implementing special "dunder" methods.
#
# For example:
#   __add__  defines what  v1 + v2  does
#   __eq__   defines what  v1 == v2  does
#   __lt__   defines what  v1 < v2  does
#
# Without these, Python wouldn't know how to add two Vectors!

class Vector:
    """A 2D vector with operator overloading.

    This lets us write natural math syntax:
      v1 + v2   instead of   v1.add(v2)
      v1 * 3    instead of   v1.scale(3)
    """

    def __init__(self, x, y):
        self.x = x
        self.y = y

    def __add__(self, other):
        """Defines v1 + v2: adds components pairwise."""
        return Vector(self.x + other.x, self.y + other.y)

    def __sub__(self, other):
        """Defines v1 - v2: subtracts components pairwise."""
        return Vector(self.x - other.x, self.y - other.y)

    def __mul__(self, scalar):
        """Defines v * number: scales both components."""
        return Vector(self.x * scalar, self.y * scalar)

    def __eq__(self, other):
        """Defines v1 == v2: True if both components match."""
        return self.x == other.x and self.y == other.y

    def __lt__(self, other):
        """Defines v1 < v2: compares by magnitude (length)."""
        return self.magnitude() < other.magnitude()

    def __abs__(self):
        """Defines abs(v): returns the magnitude."""
        return self.magnitude()

    def magnitude(self):
        """The length of the vector: sqrt(x^2 + y^2)."""
        return (self.x ** 2 + self.y ** 2) ** 0.5

    def __str__(self):
        return f"Vector({self.x}, {self.y})"

    def __repr__(self):
        return f"Vector({self.x}, {self.y})"


v1 = Vector(3, 4)
v2 = Vector(1, 2)

print(f"v1 = {v1}")             # Vector(3, 4)
print(f"v2 = {v2}")             # Vector(1, 2)
print(f"v1 + v2 = {v1 + v2}")   # Vector(4, 6)
print(f"v1 - v2 = {v1 - v2}")   # Vector(2, 2)
print(f"v1 * 3  = {v1 * 3}")    # Vector(9, 12)
print(f"v1 == v2: {v1 == v2}")   # False
print(f"v1 < v2:  {v1 < v2}")    # False (5.0 > 2.24)
print(f"|v1| = {abs(v1):.2f}")   # 5.00
print()


# =============================================================
# 4 - Operator Overloading — Currency Example
# =============================================================
# A more practical example: Money objects that enforce
# same-currency operations.

class Money:
    """Money with currency -- only same currencies can be added.

    This is a great example of why operator overloading is useful:
    you can make  price + tax  work naturally, while also
    PREVENTING bugs like adding USD + EUR (which makes no sense).
    """

    def __init__(self, amount, currency="USD"):
        self.amount = amount
        self.currency = currency

    def __add__(self, other):
        if self.currency != other.currency:
            raise ValueError(
                f"Cannot add {self.currency} and {other.currency}"
            )
        return Money(self.amount + other.amount, self.currency)

    def __sub__(self, other):
        if self.currency != other.currency:
            raise ValueError(
                f"Cannot subtract {self.currency} and {other.currency}"
            )
        return Money(self.amount - other.amount, self.currency)

    def __mul__(self, factor):
        return Money(self.amount * factor, self.currency)

    def __gt__(self, other):
        if self.currency != other.currency:
            raise ValueError("Cannot compare different currencies")
        return self.amount > other.amount

    def __str__(self):
        return f"{self.amount:.2f} {self.currency}"


price = Money(29.99, "USD")
tax = Money(2.40, "USD")
total = price + tax
print(f"Price: {price}")       # 29.99 USD
print(f"Tax:   {tax}")         # 2.40 USD
print(f"Total: {total}")       # 32.39 USD
print(f"Double: {total * 2}")  # 64.78 USD

try:
    eur = Money(25, "EUR")
    _ = price + eur   # ValueError -- can't mix currencies!
except ValueError as e:
    print(f"Error: {e}")
print()


# =============================================================
# 5 - Method Overloading (Python Style)
# =============================================================
# Many languages (Java, C++) let you define multiple methods
# with the same name but different parameter lists.  Python
# does NOT support this directly.
#
# Instead, Python achieves the same effect with:
#   - Default arguments:  def multiply(a, b=1, c=1)
#   - *args:  def add(*args) -- accepts any number of arguments
#   - **kwargs: for named optional parameters

class Calculator:
    def add(self, *args):
        """Accepts ANY number of arguments using *args.

        *args collects all positional arguments into a tuple.
        sum(args) adds them all up, regardless of how many.
        """
        return sum(args)

    def multiply(self, a, b=1, c=1):
        """Uses default arguments to handle 1, 2, or 3 parameters.

        multiply(5)     -> 5 * 1 * 1 = 5
        multiply(5, 3)  -> 5 * 3 * 1 = 15
        multiply(2,3,4) -> 2 * 3 * 4 = 24
        """
        return a * b * c


calc = Calculator()
print(f"add(1, 2):       {calc.add(1, 2)}")           # 3
print(f"add(1, 2, 3, 4): {calc.add(1, 2, 3, 4)}")    # 10
print(f"multiply(5):     {calc.multiply(5)}")          # 5
print(f"multiply(5, 3):  {calc.multiply(5, 3)}")      # 15
print(f"multiply(2,3,4): {calc.multiply(2, 3, 4)}")   # 24
print()


# =============================================================
# 6 - Polymorphism with Built-in Functions
# =============================================================
# Python's built-in functions (len, str, bool, etc.) work via
# dunder methods.  By implementing them, your custom objects
# integrate seamlessly with Python's syntax.
#
# len(playlist)       calls playlist.__len__()
# 'song' in playlist  calls playlist.__contains__('song')
# playlist[0]         calls playlist.__getitem__(0)
# for x in playlist   calls playlist.__getitem__ or __iter__

class Playlist:
    """A custom playlist that integrates with Python builtins.

    By implementing __len__, __contains__, __getitem__, and __bool__,
    our Playlist works naturally with len(), in, [], for, and if.
    """

    def __init__(self, name, songs=None):
        self.name = name
        self.songs = songs or []

    def __len__(self):
        """len(playlist) -- returns the number of songs."""
        return len(self.songs)

    def __contains__(self, song):
        """'song' in playlist -- checks if a song is in the list."""
        return song in self.songs

    def __getitem__(self, index):
        """playlist[0] -- access songs by index.
        Also enables 'for song in playlist' iteration!
        """
        return self.songs[index]

    def __bool__(self):
        """bool(playlist) -- True if the playlist has songs."""
        return len(self.songs) > 0

    def __str__(self):
        return f"Playlist '{self.name}' ({len(self)} songs)"


pl = Playlist("Road Trip", [
    "Bohemian Rhapsody", "Hotel California", "Stairway to Heaven"
])

print(pl)                                                   # 3 songs
print(f"Length: {len(pl)}")                                 # 3
print(f"Contains 'Hotel California': "
      f"{'Hotel California' in pl}")                        # True
print(f"First song: {pl[0]}")                               # Bohemian Rhapsody
print(f"Is non-empty: {bool(pl)}")                          # True

print("All songs:")
for song in pl:   # works because of __getitem__
    print(f"  - {song}")
print()


# =============================================================
# 7 - Practical Example: Notification System
# =============================================================
# A system where different notification types (email, SMS, push)
# all share the same interface (send), but each works differently.
# The send_all() function doesn't care about the specific type --
# it just calls send() on each notification.  That's polymorphism.

class Notification:
    """Base class -- defines the interface."""

    def __init__(self, recipient, message):
        self.recipient = recipient
        self.message = message

    def send(self):
        raise NotImplementedError


class EmailNotification(Notification):
    def send(self):
        return f"Email to {self.recipient}: {self.message}"


class SMSNotification(Notification):
    def send(self):
        return f"SMS to {self.recipient}: {self.message}"


class PushNotification(Notification):
    def send(self):
        return f"Push to {self.recipient}: {self.message}"


class SlackNotification(Notification):
    def __init__(self, recipient, message, channel):
        super().__init__(recipient, message)
        self.channel = channel

    def send(self):
        return (f"Slack #{self.channel} "
                f"@{self.recipient}: {self.message}")


# Polymorphism: send_all doesn't know or care about specific types.
# It just calls .send() on each object -- the right version runs
# automatically based on the object's class.
def send_all(notifications):
    for n in notifications:
        print(f"  {n.send()}")


alerts = [
    EmailNotification("alice@email.com", "Your order shipped!"),
    SMSNotification("+1234567890", "Your code: 4821"),
    PushNotification("bob_mobile", "New friend request"),
    SlackNotification("charlie", "Deploy complete", "engineering"),
]

print("Sending all notifications:")
send_all(alerts)
print()


# =============================================================
#  EXERCISES
# =============================================================
"""
EXERCISE 1 - Payment System
-----------------------------
Create:
  - Payment (base) with amount, date
  - CreditCardPayment with card_number (show last 4 digits only)
  - PayPalPayment with email
  - CryptoPayment with wallet_address (show first 6 + last 4 chars)
  - Each has process() -> returns a string describing the payment
  - Write a function process_payments(payments) that processes all


EXERCISE 2 - Custom Number: Fraction
--------------------------------------
Create a class `Fraction` with numerator and denominator.
Implement:
  - __add__, __sub__, __mul__, __truediv__
  - __eq__, __lt__, __gt__
  - __str__ -> "3/4"
  - Reduce fractions automatically (use math.gcd)
  Example:
    f1 = Fraction(1, 2)
    f2 = Fraction(1, 3)
    print(f1 + f2)   # 5/6


EXERCISE 3 - Sortable Students
--------------------------------
Create a `Student` class with name and gpa.
Implement __lt__, __eq__, __le__, __gt__, __ge__
so that students can be sorted by GPA:
  students = [Student("A", 3.5), Student("B", 3.9), Student("C", 3.2)]
  students.sort()
  # prints in order: C(3.2), A(3.5), B(3.9)


EXERCISE 4 - Custom Container: Matrix
---------------------------------------
Create a `Matrix` class for a 2D grid of numbers.
Implement:
  - __getitem__(self, pos) -- m[row, col]
  - __setitem__(self, pos, value)
  - __add__ -- element-wise addition
  - __mul__ -- scalar multiplication
  - __str__ -- pretty-printed grid
  - __eq__ -- compare two matrices


EXERCISE 5 - Animal Sounds (Full Polymorphism)
------------------------------------------------
Create an animal hierarchy where each animal has:
  - speak() -> returns its sound
  - move() -> returns how it moves
  - __str__ -> "AnimalName the ClassName"

Animals: Dog, Cat, Eagle, Fish, Snake (at least 5)

Write functions:
  - animal_chorus(animals) -> all speak at once
  - race(animals) -> all move, print order
Use duck typing -- the functions should work with ANY object
that has speak() and move() methods.
"""
