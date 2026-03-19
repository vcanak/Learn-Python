"""
=============================================================
  TOPIC 8 — COMPOSITION vs INHERITANCE
=============================================================
Two ways to build complex classes from simpler ones:

  Inheritance:  "is-a"  ->  Dog IS an Animal
  Composition:  "has-a" ->  Car HAS an Engine

REAL-WORLD ANALOGY:
  Inheritance is like genetics: a child IS a human, inheriting
  traits from parents.
  Composition is like building with LEGO: a house HAS walls,
  HAS a roof, HAS a door -- you assemble independent pieces.

Rule of thumb:
  - Use inheritance when there's a genuine "is-a" relationship
    and the child truly IS a specialised version of the parent.
  - Use composition when an object USES or CONTAINS other objects.
  - "Favour composition over inheritance" -- a well-known principle.

Why favour composition?
  - More flexible -- swap parts at runtime
  - Avoids deep, fragile inheritance hierarchies
  - Easier to test (mock individual components)
  - Follows Single Responsibility Principle
"""


# =============================================================
# 1 - Simple Composition — Car has-a Engine
# =============================================================
# Instead of inheriting from Engine, the Car CONTAINS an Engine
# as an attribute.  The Car DELEGATES engine-related work to it.
#
# This is composition: the Car is BUILT FROM smaller objects.

class Engine:
    """A standalone engine component.

    This class knows nothing about cars -- it just knows how
    to start and stop.  This makes it reusable and testable
    on its own.
    """

    def __init__(self, horsepower, fuel_type):
        self.horsepower = horsepower
        self.fuel_type = fuel_type
        self.running = False

    def start(self):
        self.running = True
        return f"Engine ({self.horsepower}HP, {self.fuel_type}) started"

    def stop(self):
        self.running = False
        return "Engine stopped"


class Transmission:
    """A standalone transmission component."""

    def __init__(self, type_name, gears):
        self.type_name = type_name
        self.gears = gears
        self.current_gear = 0

    def shift_up(self):
        if self.current_gear < self.gears:
            self.current_gear += 1
        return f"Gear: {self.current_gear}"

    def shift_down(self):
        if self.current_gear > 0:
            self.current_gear -= 1
        return f"Gear: {self.current_gear}"


class Car:
    """Car is COMPOSED of Engine + Transmission (has-a).

    The Car doesn't inherit from Engine or Transmission.
    Instead, it STORES them as attributes and DELEGATES
    work to them.  This is composition.
    """

    def __init__(self, brand, engine, transmission):
        self.brand = brand
        self.engine = engine               # composition
        self.transmission = transmission   # composition

    def start(self):
        """Delegates to self.engine.start()."""
        result = self.engine.start()
        return f"{self.brand}: {result}"

    def drive(self):
        if not self.engine.running:
            return f"{self.brand}: Can't drive -- engine is off!"
        gear = self.transmission.shift_up()
        return f"{self.brand}: Driving in {gear}"

    def stop(self):
        self.transmission.current_gear = 0
        result = self.engine.stop()
        return f"{self.brand}: {result}"


# Build a car from parts -- like assembling LEGO:
engine = Engine(200, "Petrol")
trans = Transmission("Automatic", 6)
car = Car("Toyota", engine, trans)

print(car.start())    # Toyota: Engine (200HP, Petrol) started
print(car.drive())    # Toyota: Driving in Gear: 1
print(car.drive())    # Toyota: Driving in Gear: 2
print(car.stop())     # Toyota: Engine stopped
print()


# =============================================================
# 2 - Composition with Swappable Components
# =============================================================
# One of composition's superpowers: SWAP parts at runtime.
# The Car class doesn't care whether it has a petrol engine
# or an electric battery -- it just calls .start() and .stop().
# This is duck typing + composition working together.

class Battery:
    """An electric battery -- same interface as Engine.

    Because it has start(), stop(), and running (just like Engine),
    it can be used anywhere an Engine is expected.
    No inheritance needed -- just matching method names!
    """

    def __init__(self, capacity_kwh):
        self.capacity = capacity_kwh

    def start(self):
        return f"Electric motor ({self.capacity}kWh) humming"

    def stop(self):
        return "Electric motor off"

    @property
    def running(self):
        return True  # simplified


# Same Car class, different engine type -- no code changes needed!
electric_engine = Battery(75)
tesla = Car("Tesla", electric_engine, Transmission("Single-speed", 1))

print(tesla.start())   # Tesla: Electric motor (75kWh) humming
print(tesla.drive())   # Tesla: Driving in Gear: 1
print(tesla.stop())    # Tesla: Electric motor off
print()


# =============================================================
# 3 - Composition — Computer System
# =============================================================
# A computer is composed of independent components: CPU, RAM, Storage.
# Each component is its own class with its own responsibilities.
# The Computer class assembles them and provides a unified interface.

class CPU:
    def __init__(self, model, cores, speed_ghz):
        self.model = model
        self.cores = cores
        self.speed_ghz = speed_ghz

    def __str__(self):
        return (f"{self.model} "
                f"({self.cores} cores, {self.speed_ghz}GHz)")


class RAM:
    def __init__(self, size_gb, type_name="DDR4"):
        self.size_gb = size_gb
        self.type_name = type_name

    def __str__(self):
        return f"{self.size_gb}GB {self.type_name}"


class Storage:
    def __init__(self, size_gb, type_name="SSD"):
        self.size_gb = size_gb
        self.type_name = type_name

    def __str__(self):
        return f"{self.size_gb}GB {self.type_name}"


class Computer:
    """A computer composed of CPU + RAM + Storage.

    Notice how easy it is to upgrade: just replace the component.
    """

    def __init__(self, name, cpu, ram, storage):
        self.name = name
        self.cpu = cpu
        self.ram = ram
        self.storage = storage

    def specs(self):
        return (f"{self.name}:\n"
                f"  CPU:     {self.cpu}\n"
                f"  RAM:     {self.ram}\n"
                f"  Storage: {self.storage}")

    def upgrade_ram(self, new_ram):
        """Swap out the RAM component at runtime."""
        old = self.ram
        self.ram = new_ram
        return f"RAM upgraded: {old} -> {new_ram}"


# Build a PC from components
pc = Computer(
    "Gaming PC",
    CPU("Ryzen 7", 8, 4.5),
    RAM(16, "DDR5"),
    Storage(1000, "NVMe SSD"),
)
print(pc.specs())
print()

# Upgrade at runtime -- just swap the component!
print(pc.upgrade_ram(RAM(32, "DDR5")))
print(f"New RAM: {pc.ram}")
print()


# =============================================================
# 4 - Composition for Behaviour (Strategy Pattern)
# =============================================================
# Instead of inheriting different behaviours, INJECT them.
#
# The Strategy Pattern lets you change an object's behaviour
# at runtime by swapping its components.  This is much more
# flexible than inheritance, where behaviour is fixed at
# class-definition time.
#
# EXAMPLE: Different ducks have different quack and fly behaviours.
# Instead of creating MallardDuck, RubberDuck, etc. subclasses,
# we compose Duck with interchangeable behaviour objects.

class QuackBehaviour:
    def quack(self):
        return "Quack quack!"


class SqueakBehaviour:
    def quack(self):
        return "Squeak!"


class SilentBehaviour:
    def quack(self):
        return "..."


class FlyWithWings:
    def fly(self):
        return "Flying with wings!"


class NoFly:
    def fly(self):
        return "Can't fly."


class Duck:
    """Behaviour is COMPOSED, not inherited.

    A Duck doesn't inherit QuackBehaviour -- it CONTAINS one.
    This means we can swap behaviours at runtime.
    """

    def __init__(self, name, quack_behaviour, fly_behaviour):
        self.name = name
        self.quack_behaviour = quack_behaviour
        self.fly_behaviour = fly_behaviour

    def quack(self):
        return f"{self.name}: {self.quack_behaviour.quack()}"

    def fly(self):
        return f"{self.name}: {self.fly_behaviour.fly()}"

    def set_quack_behaviour(self, new_behaviour):
        """Change behaviour at runtime!"""
        self.quack_behaviour = new_behaviour


mallard = Duck("Mallard", QuackBehaviour(), FlyWithWings())
rubber = Duck("Rubber Duck", SqueakBehaviour(), NoFly())

print(mallard.quack())   # Mallard: Quack quack!
print(mallard.fly())     # Mallard: Flying with wings!
print(rubber.quack())    # Rubber Duck: Squeak!
print(rubber.fly())      # Rubber Duck: Can't fly.

# Change behaviour at runtime -- impossible with inheritance!
rubber.set_quack_behaviour(SilentBehaviour())
print(rubber.quack())    # Rubber Duck: ...
print()


# =============================================================
# 5 - When to Use Inheritance vs Composition
# =============================================================
# USE INHERITANCE when:
#   - True "is-a" relationship (Dog IS an Animal)
#   - You want to reuse the parent's interface (polymorphism)
#   - The hierarchy is shallow (2-3 levels max)
#   - Subclass is a genuine specialisation
#
# USE COMPOSITION when:
#   - "has-a" or "uses-a" relationship (Car HAS an Engine)
#   - You need to mix behaviours from multiple sources
#   - You want to swap components at runtime
#   - The relationship might change in the future
#   - You're building from independent, reusable parts
#
# ANTI-PATTERNS to avoid:
#   - Deep inheritance hierarchies (> 3 levels)
#   - Inheriting just to reuse code (use composition instead)
#   - "God classes" that do everything
#   - Multiple inheritance spaghetti


# =============================================================
# 6 - Practical Example: RPG Character System
# =============================================================
# This example uses BOTH inheritance (for character types) and
# composition (for equipment and abilities).
#
# Character types (Warrior, Mage) use INHERITANCE because a
# Warrior IS a Character (genuine "is-a").
#
# Equipment (Weapon, Armor, Spell) uses COMPOSITION because a
# character HAS a weapon (genuine "has-a").  You can equip
# different weapons -- the character isn't defined by its weapon.

class Weapon:
    def __init__(self, name, damage):
        self.name = name
        self.damage = damage

    def __str__(self):
        return f"{self.name} ({self.damage} dmg)"


class Armor:
    def __init__(self, name, defense):
        self.name = name
        self.defense = defense

    def __str__(self):
        return f"{self.name} ({self.defense} def)"


class Spell:
    def __init__(self, name, power, mana_cost):
        self.name = name
        self.power = power
        self.mana_cost = mana_cost

    def __str__(self):
        return f"{self.name} (power={self.power}, cost={self.mana_cost})"


class Character:
    """Base character -- uses COMPOSITION for equipment.

    Equipment is stored as attributes (weapon, armor, spells).
    These can be swapped at runtime -- that's composition's strength.
    """

    def __init__(self, name, health, mana=0):
        self.name = name
        self.health = health
        self.mana = mana
        self.weapon = None     # composition -- can be swapped
        self.armor = None      # composition -- can be swapped
        self.spells = []       # composition -- can add/remove

    def equip_weapon(self, weapon):
        self.weapon = weapon
        return f"{self.name} equipped {weapon}"

    def equip_armor(self, armor):
        self.armor = armor
        return f"{self.name} equipped {armor}"

    def learn_spell(self, spell):
        self.spells.append(spell)
        return f"{self.name} learned {spell.name}"

    def attack(self, target):
        """Attack another character.

        Damage comes from the WEAPON (composition).
        Defense comes from the target's ARMOR (composition).
        """
        if self.weapon is None:
            dmg = 5  # unarmed
        else:
            dmg = self.weapon.damage

        defense = target.armor.defense if target.armor else 0
        actual_dmg = max(1, dmg - defense)
        target.health -= actual_dmg
        weapon_name = self.weapon.name if self.weapon else "fists"
        return (f"{self.name} attacks {target.name} with "
                f"{weapon_name} -> {actual_dmg} damage "
                f"(HP: {target.health})")

    def status(self):
        weapon_str = str(self.weapon) if self.weapon else "None"
        armor_str = str(self.armor) if self.armor else "None"
        return (f"{self.name}: HP={self.health}, Mana={self.mana}, "
                f"Weapon={weapon_str}, Armor={armor_str}")


# Inheritance for character TYPES (genuine "is-a")
class Warrior(Character):
    """A Warrior IS a Character with extra health and shield bash."""

    def __init__(self, name):
        super().__init__(name, health=150, mana=20)

    def shield_bash(self, target):
        dmg = 15
        target.health -= dmg
        return f"{self.name} shield bashes {target.name} -> {dmg} damage!"


class Mage(Character):
    """A Mage IS a Character with extra mana and spell casting."""

    def __init__(self, name):
        super().__init__(name, health=80, mana=100)

    def cast_spell(self, spell_name, target):
        spell = next(
            (s for s in self.spells if s.name == spell_name), None
        )
        if spell is None:
            return f"{self.name} doesn't know {spell_name}!"
        if self.mana < spell.mana_cost:
            return f"{self.name} doesn't have enough mana!"
        self.mana -= spell.mana_cost
        target.health -= spell.power
        return (f"{self.name} casts {spell.name} on {target.name} "
                f"-> {spell.power} damage! (HP: {target.health})")


# Build characters with composed equipment
warrior = Warrior("Thorin")
print(warrior.equip_weapon(Weapon("Battleaxe", 25)))
print(warrior.equip_armor(Armor("Plate Mail", 15)))

mage = Mage("Gandalf")
print(mage.equip_weapon(Weapon("Staff", 10)))
print(mage.learn_spell(Spell("Fireball", 40, 30)))
print(mage.learn_spell(Spell("Ice Shard", 20, 15)))

print(f"\n{warrior.status()}")
print(mage.status())

print("\n--- Battle ---")
print(warrior.attack(mage))
print(mage.cast_spell("Fireball", warrior))
print(warrior.shield_bash(mage))
print(mage.cast_spell("Ice Shard", warrior))
print(f"\n{warrior.status()}")
print(mage.status())
print()


# =============================================================
#  EXERCISES
# =============================================================
"""
EXERCISE 1 - Music Player
---------------------------
Create with composition:
  - Song(title, artist, duration_sec)
  - Playlist(name, songs=[])
  - Speaker(brand, volume=50)
  - MusicPlayer composed of: current_playlist, speaker
    Methods: play(), next_track(), set_volume(), now_playing()


EXERCISE 2 - Restaurant System
--------------------------------
Create:
  - MenuItem(name, price, category)
  - Menu composed of MenuItems
    Methods: add_item(), remove_item(), items_by_category(), __str__
  - Order composed of MenuItems
    Methods: add_item(), remove_item(), total(), __str__
  - Restaurant composed of Menu + list of Orders
    Methods: take_order(), daily_revenue(), popular_items()


EXERCISE 3 - Notification Builder (Composition + Strategy)
------------------------------------------------------------
Create:
  - MessageFormatter (abstract) with format(message) method
    Implementations: PlainFormatter, HTMLFormatter, MarkdownFormatter
  - Sender (abstract) with send(formatted_message)
    Implementations: EmailSender, SMSSender, ConsoleSender
  - Notification composed of: formatter + sender
    Method: notify(message) -> formats then sends

  n = Notification(HTMLFormatter(), EmailSender("alice@test.com"))
  n.notify("Hello!")  # Formats to HTML, sends via email


EXERCISE 4 - School System
----------------------------
Design a School system using composition:
  - Address(street, city, zip_code)
  - Person(name, age, address) -- base class
  - Student(Person) with student_id, grades
  - Teacher(Person) with subject, salary
  - Classroom(room_number, teacher, students=[])
  - School composed of: name, address, classrooms, teachers
    Methods: enroll_student(), assign_teacher(), total_students(),
             find_student(name), average_gpa()


EXERCISE 5 - Logging Framework (Composition)
----------------------------------------------
Create:
  - LogFormatter (abstract): format(level, message, timestamp)
    Implementations: SimpleFormatter, JSONFormatter, ColorFormatter
  - LogDestination (abstract): write(formatted_message)
    Implementations: ConsoleDestination, FileDestination,
                     MemoryDestination
  - Logger composed of: name, formatter, list of destinations
    Methods: info(), warning(), error(), debug()
    Each log call formats the message then writes to ALL destinations.
"""
