"""
=============================================================
  TOPIC 4 — INHERITANCE  (Kalitim)
=============================================================
Inheritance lets a class (child/subclass) REUSE and EXTEND
the attributes and methods of another class (parent/superclass).

REAL-WORLD ANALOGY:
  Think of a "Vehicle" form.  It has fields like brand, year,
  and colour that EVERY vehicle needs.  A "Car" form inherits
  all those fields and adds car-specific ones (number of doors).
  A "Truck" form inherits them too and adds truck-specific ones
  (payload capacity).  You don't re-write the common fields —
  you INHERIT them.

Key ideas:
  - "is-a" relationship: a Dog IS an Animal, a Car IS a Vehicle.
  - Child inherits ALL attributes and methods from the parent.
  - Child can OVERRIDE (replace) parent methods.
  - Child can EXTEND (add new) methods and attributes.
  - super() calls the parent's version of a method.
  - Python supports multiple inheritance (covered later).
"""


# =============================================================
# 1 - Basic Inheritance
# =============================================================
# The syntax is:  class Child(Parent):
# The child automatically gets everything the parent has.

class Animal:
    """Base (parent) class.

    Every animal has a name and species, and can speak.
    This is the GENERAL blueprint that all animals share.
    """

    def __init__(self, name, species):
        self.name = name
        self.species = species

    def speak(self):
        """Default behaviour -- subclasses will override this."""
        return f"{self.name} makes a sound."

    def __str__(self):
        return f"{self.name} ({self.species})"


class Dog(Animal):
    """Child class -- inherits from Animal.

    Dog(Animal) means "Dog inherits from Animal".
    Dog gets __init__, speak(), and __str__ from Animal for free.
    We can OVERRIDE speak() to make dogs bark, and ADD new
    methods like fetch() that only dogs have.
    """

    def __init__(self, name, breed):
        # super() gives us access to the PARENT class (Animal).
        # super().__init__(...) calls Animal.__init__ to set
        # self.name and self.species -- we don't duplicate that code.
        super().__init__(name, species="Dog")
        self.breed = breed              # NEW attribute only dogs have

    def speak(self):
        """OVERRIDE -- replaces the parent's speak() for dogs."""
        return f"{self.name} says: Woof!"

    def fetch(self, item):
        """EXTEND -- a new method that only dogs have."""
        return f"{self.name} fetches the {item}!"


class Cat(Animal):
    """Another child class with its own overrides."""

    def __init__(self, name, indoor=True):
        super().__init__(name, species="Cat")
        self.indoor = indoor

    def speak(self):
        return f"{self.name} says: Meow!"

    def purr(self):
        return f"{self.name} purrs... rrrrr"


# Usage
dog = Dog("Buddy", "Labrador")
cat = Cat("Whiskers", indoor=True)

print(dog)                # Buddy (Dog)  -- inherited __str__
print(dog.speak())        # Buddy says: Woof!  -- overridden
print(dog.fetch("ball"))  # Buddy fetches the ball!  -- new method

print(cat)                # Whiskers (Cat)
print(cat.speak())        # Whiskers says: Meow!
print(cat.purr())         # Whiskers purrs... rrrrr

# isinstance checks -- "is this object a <class>?"
print(f"\nIs dog an Animal? {isinstance(dog, Animal)}")   # True
print(f"Is cat a Dog?    {isinstance(cat, Dog)}")         # False
print(f"Is dog a Dog?    {isinstance(dog, Dog)}")         # True
print()


# =============================================================
# 2 - super() in Depth
# =============================================================
# super() returns a proxy to the PARENT class.
# Most commonly used in __init__ to set up inherited attributes
# without duplicating the parent's code.
#
# You can also use super() in OTHER methods to call the parent's
# version and then ADD extra behaviour on top.

class Vehicle:
    def __init__(self, brand, year):
        self.brand = brand
        self.year = year
        self.is_running = False

    def start(self):
        self.is_running = True
        return f"{self.brand} engine started."

    def stop(self):
        self.is_running = False
        return f"{self.brand} engine stopped."


class ElectricCar(Vehicle):
    def __init__(self, brand, year, battery_kwh):
        # Reuse Vehicle.__init__ for brand, year, is_running.
        super().__init__(brand, year)
        # Add EV-specific attributes:
        self.battery_kwh = battery_kwh
        self.charge_level = 100

    def start(self):
        """Override -- calls the parent's start() first,
        then adds EV-specific output.

        super().start() runs Vehicle.start(), which sets
        self.is_running = True and returns a string.
        We then append our own message.
        """
        result = super().start()           # call parent's start()
        return result + " (Electric -- silent mode)"

    def charge(self):
        """New method -- only electric cars have this."""
        self.charge_level = 100
        return f"{self.brand} fully charged!"


tesla = ElectricCar("Tesla", 2024, 75)
print(tesla.start())        # Tesla engine started. (Electric -- silent mode)
print(tesla.charge())       # Tesla fully charged!
print(tesla.stop())         # Tesla engine stopped. (inherited as-is)
print()


# =============================================================
# 3 - Multi-level Inheritance (Grandparent -> Parent -> Child)
# =============================================================
# Inheritance can go multiple levels deep:
#   LivingThing -> Plant -> Flower
#
# Flower inherits from Plant AND from LivingThing (through Plant).
# It can use methods from ANY ancestor in the chain.

class LivingThing:
    def __init__(self, name):
        self.name = name
        self.alive = True

    def die(self):
        self.alive = False
        return f"{self.name} has perished."


class Plant(LivingThing):
    def __init__(self, name, plant_type):
        super().__init__(name)
        self.plant_type = plant_type

    def photosynthesize(self):
        return f"{self.name} absorbs sunlight."


class Flower(Plant):
    def __init__(self, name, color):
        super().__init__(name, plant_type="Flower")
        self.color = color

    def bloom(self):
        return f"{self.name} blooms with {self.color} petals!"


rose = Flower("Rose", "red")
print(rose.bloom())             # Rose blooms with red petals!
print(rose.photosynthesize())   # Rose absorbs sunlight. (from Plant)
print(rose.die())               # Rose has perished. (from LivingThing)
print(f"Alive? {rose.alive}")   # False

# Method Resolution Order (MRO) -- the lookup chain Python follows
# when you call a method.  It searches left to right, bottom to top:
print(f"\nMRO: {[c.__name__ for c in Flower.__mro__]}")
# ['Flower', 'Plant', 'LivingThing', 'object']
print()


# =============================================================
# 4 - Multiple Inheritance
# =============================================================
# A class can inherit from MORE THAN ONE parent.
#
# SYNTAX: class Duck(Animal, Flyable, Swimmable)
#
# The Duck class gets methods from ALL three parents.
# Use with caution -- can get confusing with complex hierarchies.

class Flyable:
    """A mixin class -- adds flying ability."""
    def fly(self):
        return f"{self.name} is flying!"


class Swimmable:
    """A mixin class -- adds swimming ability."""
    def swim(self):
        return f"{self.name} is swimming!"


class Duck(Animal, Flyable, Swimmable):
    """Duck inherits from Animal AND Flyable AND Swimmable.

    It gets: name, species, speak(), __str__ from Animal
             fly() from Flyable
             swim() from Swimmable
    """

    def __init__(self, name):
        super().__init__(name, species="Duck")

    def speak(self):
        return f"{self.name} says: Quack!"


donald = Duck("Donald")
print(donald.speak())   # Quack!
print(donald.fly())     # Donald is flying!
print(donald.swim())    # Donald is swimming!

print(f"\nDuck MRO: {[c.__name__ for c in Duck.__mro__]}")
# ['Duck', 'Animal', 'Flyable', 'Swimmable', 'object']
print()


# =============================================================
# 5 - The Diamond Problem & MRO
# =============================================================
# When two parent classes share a common grandparent, you get
# a "diamond" shape in the inheritance graph:
#
#        A
#       / \
#      B   C
#       \ /
#        D
#
# Which version of A's methods does D get?  B's or C's?
# Python solves this with C3 linearisation -- each class
# appears only ONCE in the MRO.  The order in the class
# definition determines priority (left to right).


class A:
    def greet(self):
        return "Hello from A"


class B(A):
    def greet(self):
        return "Hello from B"


class C(A):
    def greet(self):
        return "Hello from C"


class D(B, C):
    pass   # inherits greet -- but from B or C?


d = D()
print(d.greet())   # "Hello from B"  -- B comes first in D(B, C)
print(f"D MRO: {[c.__name__ for c in D.__mro__]}")
# ['D', 'B', 'C', 'A', 'object']
print()


# =============================================================
# 6 - issubclass() and isinstance()
# =============================================================
# isinstance(obj, Class)  -> is this OBJECT an instance of Class?
# issubclass(Child, Parent) -> is this CLASS a subclass of another?
#
# Both also check the full inheritance chain (grandparents etc.)

print(f"issubclass(Dog, Animal):   {issubclass(Dog, Animal)}")      # True
print(f"issubclass(Animal, Dog):   {issubclass(Animal, Dog)}")      # False
print(f"issubclass(Duck, Flyable): {issubclass(Duck, Flyable)}")    # True
print(f"issubclass(Dog, object):   {issubclass(Dog, object)}")      # True
# ^ Everything inherits from 'object' -- it's the ultimate base class.
print()


# =============================================================
# 7 - Practical Example: Employee Hierarchy
# =============================================================
# A realistic example showing how inheritance models a company
# structure where different employee types share common
# attributes (name, salary) but have specialised behaviour.

class Employee:
    """Base class for all employees."""

    def __init__(self, name, salary):
        self.name = name
        self.salary = salary

    def get_annual_salary(self):
        return self.salary * 12

    def __str__(self):
        return f"{self.name} (${self.salary}/mo)"


class Manager(Employee):
    """A Manager IS an Employee, plus they manage a team."""

    def __init__(self, name, salary, department):
        super().__init__(name, salary)
        self.department = department
        self.team = []

    def add_to_team(self, employee):
        self.team.append(employee)
        return f"{employee.name} added to {self.department}"

    def team_cost(self):
        """Total annual salary of the manager + their team."""
        total = self.get_annual_salary()
        for emp in self.team:
            total += emp.get_annual_salary()
        return total

    def __str__(self):
        return f"Manager {self.name} ({self.department})"


class Developer(Employee):
    """A Developer IS an Employee who writes code."""

    def __init__(self, name, salary, language):
        super().__init__(name, salary)
        self.language = language

    def code(self):
        return f"{self.name} is coding in {self.language}."

    def __str__(self):
        return f"Dev {self.name} [{self.language}]"


class Intern(Employee):
    """An Intern IS an Employee who is still learning."""

    def __init__(self, name, salary, school):
        super().__init__(name, salary)
        self.school = school

    def learn(self):
        return f"{self.name} from {self.school} is learning!"


# Build a team
mgr = Manager("Sarah", 10000, "Engineering")
dev1 = Developer("Tom", 7000, "Python")
dev2 = Developer("Jane", 7500, "JavaScript")
intern = Intern("Alex", 2000, "MIT")

print(mgr.add_to_team(dev1))
print(mgr.add_to_team(dev2))
print(mgr.add_to_team(intern))

print(f"\n{mgr}")
for emp in mgr.team:
    print(f"  -> {emp}")

print(f"\nTotal team cost: ${mgr.team_cost():,}/year")
print(dev1.code())
print(intern.learn())
print()


# =============================================================
#  EXERCISES
# =============================================================
"""
EXERCISE 1 - Shape Hierarchy
------------------------------
Create:
  - Shape (base) with attribute color
  - Rectangle(Shape) with width, height -> area(), perimeter()
  - Circle(Shape) with radius -> area(), perimeter()
  - Square(Rectangle) -- only takes side length
  Each class should have __str__ showing the shape details.


EXERCISE 2 - Media Library
----------------------------
Create:
  - Media (base) with title, year
  - Movie(Media) with director, duration_min
  - Song(Media) with artist, duration_sec
  - Podcast(Media) with host, episodes (int)
  - Each has a summary() method returning a one-line description.
  - Create a library (list) with 2 of each, loop and print summaries.


EXERCISE 3 - Game Characters (Multiple Inheritance)
-----------------------------------------------------
Create:
  - Character (base) with name, health, attack_power
  - Healer mixin with heal(target) -- restores 20 HP
  - Warrior mixin with rage_attack(target) -- deals 2x damage
  - Paladin(Character, Healer, Warrior) -- has all abilities
  - Simulate a battle sequence between 2 characters.


EXERCISE 4 - Bank Account Hierarchy
-------------------------------------
Create:
  - BankAccount (base) with owner, balance, deposit(), withdraw()
  - SavingsAccount(BankAccount) with interest_rate
    -> apply_interest() adds interest to balance
  - CheckingAccount(BankAccount) with overdraft_limit
    -> withdraw() allows going negative up to -overdraft_limit
  - BusinessAccount(CheckingAccount) with transaction_fee
    -> withdraw() charges a fee on every withdrawal


EXERCISE 5 - University System
--------------------------------
Create:
  - Person with name, age
  - Student(Person) with student_id, courses (list)
    -> enroll(course), drop(course)
  - Professor(Person) with department, courses_taught (list)
    -> assign_course(course)
  - TeachingAssistant(Student, Professor) -- is both a student
    and teaches. Handle the diamond problem properly using super().
  Print the MRO for TeachingAssistant.
"""
