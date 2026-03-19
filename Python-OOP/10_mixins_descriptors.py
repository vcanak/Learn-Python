"""
=============================================================
  TOPIC 10 — MIXINS, DESCRIPTORS & METACLASSES
=============================================================
Covers:
  1. Mixins       -- small, reusable behaviour injectors
     - JsonMixin, LogMixin, ValidateMixin
     - SerializableMixin (multiple formats)
     - ComparableMixin (total ordering from one method)
     - ObservableMixin (event subscription)
  2. Descriptors  -- the mechanism behind properties
     - The descriptor protocol (__get__, __set__, __delete__)
     - __set_name__: automatic attribute name discovery
     - Data vs non-data descriptors
     - Practical validators and type checkers
  3. Metaclasses  -- classes that create classes
     - type() as a metaclass
     - Custom metaclasses
     - Singleton pattern with metaclass
     - When to use metaclasses vs class decorators

WHY MIXINS?
  Imagine you have 10 different classes and you want them ALL
  to be JSON-serialisable.  You could copy-paste to_json() into
  each class, or you could write it ONCE in a mixin and "mix it
  in" to any class that needs it.  Mixins are the DRY principle
  (Don't Repeat Yourself) applied to class behaviour.

WHY DESCRIPTORS?
  Properties (@property) are great for one attribute.  But if
  you have 10 attributes that all need the same validation
  (e.g., "must be positive"), writing 10 @property blocks is
  tedious.  Descriptors let you write the validation ONCE and
  reuse it for any number of attributes.

WHY METACLASSES?
  Regular classes create objects.  Metaclasses create CLASSES.
  They're the most advanced OOP concept in Python and are rarely
  needed -- but when you need them, nothing else will do.
"""

import json
import time
from dataclasses import dataclass  # noqa: F401
from abc import ABC, abstractmethod  # noqa: F401 (used in exercises)


# =============================================================
# 1 - Mixins -- Reusable Behaviour Blocks
# =============================================================
# A mixin is a small class that provides specific functionality
# meant to be "mixed in" to other classes via multiple inheritance.
#
# KEY CHARACTERISTICS:
#   - Usually doesn't have __init__
#   - Provides 1-2 focused methods
#   - NOT meant to be used on its own
#   - Name often ends with "Mixin"
#
# REAL-WORLD ANALOGY:
#   Think of mixins like smartphone accessories.  Your phone
#   (base class) works fine on its own.  But you can add a
#   case (ProtectionMixin), a screen protector (ScreenMixin),
#   a pop socket (GripMixin).  Each accessory adds ONE focused
#   capability without changing the phone itself.


# -------------------------------------------------------------
# 1.1 - JsonMixin: JSON Serialisation
# -------------------------------------------------------------

class JsonMixin:
    """Adds JSON serialisation to any class.

    to_json()  -> converts the object to a JSON string.
    from_json() -> creates an object from a JSON string.
    This works with ANY class because it uses __dict__,
    which every Python object has.
    """

    def to_json(self, indent=None):
        return json.dumps(self.__dict__, default=str, indent=indent)

    @classmethod
    def from_json(cls, json_str):
        data = json.loads(json_str)
        return cls(**data)


# -------------------------------------------------------------
# 1.2 - LogMixin: Logging Capability
# -------------------------------------------------------------

class LogMixin:
    """Adds logging capability to any class.

    Prints the class name automatically so you know
    which object is logging.  In production, you'd use
    Python's logging module instead of print.
    """

    def log(self, message, level="INFO"):
        timestamp = time.strftime("%H:%M:%S")
        print(
            f"  [{timestamp}] [{level}] "
            f"[{self.__class__.__name__}] {message}"
        )

    def log_error(self, message):
        self.log(message, level="ERROR")

    def log_debug(self, message):
        self.log(message, level="DEBUG")


# -------------------------------------------------------------
# 1.3 - ValidateMixin: Validation Hook
# -------------------------------------------------------------

class ValidateMixin:
    """Adds a validation hook to any class.

    Checks that no attribute is None.  Override validate()
    in subclasses for custom validation logic.
    """

    def validate(self):
        for attr, value in self.__dict__.items():
            if attr.startswith("_"):
                continue  # skip private attributes
            if value is None:
                raise ValueError(f"{attr} cannot be None")
        return True


# Demonstration: combining all three mixins
@dataclass
class User(JsonMixin, LogMixin, ValidateMixin):
    """User class with JSON, logging, AND validation.

    We didn't write any serialisation, logging, or validation
    code in this class -- it all comes from the mixins!
    """
    name: str
    email: str
    age: int


user = User("Alice", "alice@test.com", 25)
user.log("User created")
print(f"JSON: {user.to_json()}")
print(f"Valid: {user.validate()}")

# Reconstruct from JSON
user2 = User.from_json(
    '{"name": "Bob", "email": "bob@test.com", "age": 30}'
)
print(f"From JSON: {user2}")
print()


# -------------------------------------------------------------
# 1.4 - SerializableMixin: Multiple Export Formats
# -------------------------------------------------------------
# A more practical mixin that supports JSON, CSV, and dict.

class SerializableMixin:
    """Adds multiple serialisation formats to any class.

    Supports: dict, JSON, CSV header + row.
    Works by reading __dict__ to discover all attributes.
    """

    def to_dict(self):
        """Convert to dictionary, excluding private attrs."""
        return {
            k: v for k, v in self.__dict__.items()
            if not k.startswith("_")
        }

    def to_json(self, indent=None):
        """Convert to JSON string."""
        return json.dumps(self.to_dict(), default=str, indent=indent)

    def to_csv_header(self):
        """Return CSV header line."""
        return ",".join(self.to_dict().keys())

    def to_csv_row(self):
        """Return CSV data line."""
        return ",".join(str(v) for v in self.to_dict().values())

    @classmethod
    def from_dict(cls, data):
        """Create instance from dictionary."""
        return cls(**data)


# -------------------------------------------------------------
# 1.5 - ComparableMixin: Total Ordering from One Method
# -------------------------------------------------------------
# If your class has a natural sort key, this mixin gives you
# all 6 comparison operators from just one method.

class ComparableMixin:
    """Provides all comparison operators.

    Subclasses must define _compare_key() returning a value
    that supports < and ==.  The mixin provides:
    __eq__, __ne__, __lt__, __le__, __gt__, __ge__

    WHY? Writing all 6 comparison methods by hand is tedious.
    Define ONE key and get them all!
    """

    def _compare_key(self):
        raise NotImplementedError(
            "Subclass must implement _compare_key()"
        )

    def __eq__(self, other):
        if not isinstance(other, self.__class__):
            return NotImplemented
        return self._compare_key() == other._compare_key()

    def __ne__(self, other):
        if not isinstance(other, self.__class__):
            return NotImplemented
        return self._compare_key() != other._compare_key()

    def __lt__(self, other):
        if not isinstance(other, self.__class__):
            return NotImplemented
        return self._compare_key() < other._compare_key()

    def __le__(self, other):
        if not isinstance(other, self.__class__):
            return NotImplemented
        return self._compare_key() <= other._compare_key()

    def __gt__(self, other):
        if not isinstance(other, self.__class__):
            return NotImplemented
        return self._compare_key() > other._compare_key()

    def __ge__(self, other):
        if not isinstance(other, self.__class__):
            return NotImplemented
        return self._compare_key() >= other._compare_key()


# Demonstration of ComparableMixin
class Product(SerializableMixin, ComparableMixin):
    """Product with serialisation AND comparison from mixins."""

    def __init__(self, name, price, quantity=0):
        self.name = name
        self.price = price
        self.quantity = quantity

    def _compare_key(self):
        """Sort by price, then by name."""
        return (self.price, self.name)

    def __repr__(self):
        return f"Product({self.name!r}, ${self.price})"


products = [
    Product("Keyboard", 79.99, 50),
    Product("Mouse", 29.99, 100),
    Product("Monitor", 299.99, 20),
    Product("USB Cable", 9.99, 200),
]

print("ComparableMixin demo:")
products.sort()  # uses __lt__ from ComparableMixin
for p in products:
    print(f"  {p}")

print("\nSerializableMixin demo:")
print(f"  CSV header: {products[0].to_csv_header()}")
for p in products:
    print(f"  CSV row: {p.to_csv_row()}")
print()


# -------------------------------------------------------------
# 1.6 - ObservableMixin: Event Subscription
# -------------------------------------------------------------
# Implements the Observer pattern as a mixin so ANY class can
# emit events and have listeners subscribe to them.

class ObservableMixin:
    """Adds event subscription and notification to any class.

    on(event, callback)  -- subscribe to an event.
    emit(event, *args)   -- notify all subscribers.
    off(event, callback) -- unsubscribe from an event.

    REAL-WORLD ANALOGY:
      Like a newsletter.  You subscribe (on), receive updates
      (emit triggers your callback), and can unsubscribe (off).
    """

    def _ensure_listeners(self):
        """Lazily initialise the listeners dict."""
        if not hasattr(self, "_listeners"):
            self._listeners = {}

    def on(self, event, callback):
        """Subscribe: register a callback for an event."""
        self._ensure_listeners()
        if event not in self._listeners:
            self._listeners[event] = []
        self._listeners[event].append(callback)

    def off(self, event, callback):
        """Unsubscribe: remove a callback from an event."""
        self._ensure_listeners()
        if event in self._listeners:
            self._listeners[event] = [
                cb for cb in self._listeners[event]
                if cb != callback
            ]

    def emit(self, event, *args, **kwargs):
        """Notify: call all registered callbacks for this event."""
        self._ensure_listeners()
        for callback in self._listeners.get(event, []):
            callback(*args, **kwargs)


# Demonstration: Store with events
class Store(ObservableMixin):
    """A store that emits events when inventory changes.

    Other parts of the system can LISTEN for these events
    without the Store knowing who's listening.
    This is loose coupling -- the Store doesn't depend on
    any specific listener class.
    """

    def __init__(self):
        self._inventory = {}

    def add_product(self, name, qty):
        self._inventory[name] = self._inventory.get(name, 0) + qty
        self.emit("product_added", name, qty)

    def sell(self, name, qty):
        if self._inventory.get(name, 0) < qty:
            self.emit("out_of_stock", name)
            return
        self._inventory[name] -= qty
        self.emit("product_sold", name, qty)
        if self._inventory[name] == 0:
            self.emit("out_of_stock", name)


# Listeners (observers)
store = Store()
store.on("product_added",
         lambda n, q: print(f"  Added: {n} x{q}"))
store.on("product_sold",
         lambda n, q: print(f"  Sold: {n} x{q}"))
store.on("out_of_stock",
         lambda n: print(f"  WARNING: {n} is out of stock!"))

print("ObservableMixin demo:")
store.add_product("Widget", 3)
store.sell("Widget", 2)
store.sell("Widget", 1)
store.sell("Widget", 1)   # out of stock
print()


# =============================================================
# 2 - Descriptors -- The Mechanism Behind Properties
# =============================================================
# A descriptor is an object that defines __get__, __set__,
# and/or __delete__.  Properties ARE descriptors under the hood.
#
# WHY DESCRIPTORS?
#   If you have the SAME validation logic for multiple attributes
#   (e.g., "must be between 0 and 100"), a descriptor lets you
#   write that logic ONCE and reuse it.  Without descriptors,
#   you'd need a separate @property for each attribute.
#
# THE DESCRIPTOR PROTOCOL:
#   __get__(self, obj, objtype)  -- called when reading attr
#   __set__(self, obj, value)    -- called when writing attr
#   __delete__(self, obj)        -- called when deleting attr
#   __set_name__(self, owner, name) -- called when class is created
#
# DATA vs NON-DATA DESCRIPTORS:
#   Data descriptor: defines __set__ and/or __delete__
#     -> Takes priority over instance __dict__
#     -> Example: property, Validated (below)
#   Non-data descriptor: defines only __get__
#     -> Instance __dict__ takes priority
#     -> Example: functions (methods), staticmethod, classmethod
#
# LOOKUP ORDER:
#   1. Data descriptors (from class)
#   2. Instance __dict__
#   3. Non-data descriptors (from class)
#
# This is why properties work: they're data descriptors and
# take priority over instance __dict__.


# -------------------------------------------------------------
# 2.1 - Basic Descriptor with __set_name__
# -------------------------------------------------------------
# __set_name__ is called automatically by Python when a
# descriptor is assigned to a class attribute.  It tells the
# descriptor its own attribute name, so you don't have to
# pass the name manually.

class Validated:
    """A reusable descriptor that validates values on assignment.

    Usage:
        class MyClass:
            health = Validated(min_value=0, max_value=100)
            level = Validated(min_value=1, max_value=99)

    Now MyClass.health and MyClass.level are both validated
    automatically -- no @property boilerplate needed!

    HOW IT WORKS:
      1. When Python creates MyClass, it calls __set_name__
         for each Validated instance, passing the attribute name.
      2. When you do obj.health = 50, Python calls __set__.
      3. When you do print(obj.health), Python calls __get__.
      4. The actual value is stored in obj._health (with underscore).
    """

    def __init__(self, min_value=None, max_value=None):
        self.min_value = min_value
        self.max_value = max_value

    def __set_name__(self, owner, name):
        """Called automatically when the descriptor is assigned
        to a class attribute.

        Parameters:
          owner -- the class that owns this descriptor (e.g., GameCharacter)
          name  -- the attribute name (e.g., 'health')

        We store the name so __get__/__set__ know where to
        store the actual value in the instance's __dict__.
        """
        self.name = name
        self.storage_name = f"_{name}"

    def __get__(self, obj, objtype=None):
        """Called when you READ the attribute (obj.health).

        If obj is None, it means someone accessed the descriptor
        on the CLASS itself (MyClass.health), not an instance.
        In that case, we return the descriptor object itself.
        """
        if obj is None:
            return self
        return getattr(obj, self.storage_name, None)

    def __set__(self, obj, value):
        """Called when you WRITE the attribute (obj.health = 50).
        This is where validation happens.
        """
        if self.min_value is not None and value < self.min_value:
            raise ValueError(
                f"{self.name} must be >= {self.min_value}, "
                f"got {value}"
            )
        if self.max_value is not None and value > self.max_value:
            raise ValueError(
                f"{self.name} must be <= {self.max_value}, "
                f"got {value}"
            )
        setattr(obj, self.storage_name, value)


class GameCharacter:
    """Uses Validated descriptors for automatic validation.

    health, level, and name are all validated automatically
    thanks to the Validated descriptor -- no @property needed!
    """
    health = Validated(min_value=0, max_value=100)
    level = Validated(min_value=1, max_value=99)
    name = Validated()

    def __init__(self, name, health, level):
        self.name = name       # calls Validated.__set__
        self.health = health   # calls Validated.__set__
        self.level = level     # calls Validated.__set__

    def __str__(self):
        return f"{self.name} (HP:{self.health}, Lv:{self.level})"


hero = GameCharacter("Hero", 100, 1)
print(f"Descriptor demo: {hero}")

hero.health = 50
print(f"After damage: {hero}")

try:
    hero.health = -10
except ValueError as e:
    print(f"Validation: {e}")

try:
    hero.level = 100
except ValueError as e:
    print(f"Validation: {e}")
print()


# -------------------------------------------------------------
# 2.2 - TypeChecked Descriptor
# -------------------------------------------------------------
# A descriptor that enforces type checking on assignment.

class TypeChecked:
    """Descriptor that enforces a specific type.

    Usage:
        class Person:
            name = TypeChecked(str)
            age = TypeChecked(int)
            height = TypeChecked((int, float))

    Now Person.name only accepts strings, Person.age only
    accepts ints, etc.  Trying to assign the wrong type
    raises TypeError.
    """

    def __init__(self, expected_type):
        self.expected_type = expected_type

    def __set_name__(self, owner, name):
        self.name = name
        self.storage_name = f"_{name}"

    def __get__(self, obj, objtype=None):
        if obj is None:
            return self
        return getattr(obj, self.storage_name, None)

    def __set__(self, obj, value):
        if not isinstance(value, self.expected_type):
            if isinstance(self.expected_type, tuple):
                type_names = "/".join(
                    t.__name__ for t in self.expected_type
                )
            else:
                type_names = self.expected_type.__name__
            raise TypeError(
                f"{self.name} must be {type_names}, "
                f"got {type(value).__name__}"
            )
        setattr(obj, self.storage_name, value)


class Person:
    """Uses TypeChecked descriptor for type enforcement."""
    name = TypeChecked(str)
    age = TypeChecked(int)
    height = TypeChecked((int, float))

    def __init__(self, name, age, height):
        self.name = name
        self.age = age
        self.height = height

    def __repr__(self):
        return f"Person({self.name!r}, age={self.age}, h={self.height})"


print("TypeChecked descriptor:")
p = Person("Alice", 30, 5.6)
print(f"  {p}")

try:
    p.age = "thirty"  # TypeError!
except TypeError as e:
    print(f"  Type error: {e}")

try:
    p.name = 42  # TypeError!
except TypeError as e:
    print(f"  Type error: {e}")
print()


# -------------------------------------------------------------
# 2.3 - Non-Data Descriptor Example
# -------------------------------------------------------------
# A non-data descriptor only defines __get__.
# Instance __dict__ takes priority over non-data descriptors,
# so you can "override" a non-data descriptor per instance.

class LazyProperty:
    """Non-data descriptor that computes a value once and caches it.

    On first access, it calls the function and stores the result
    in the instance's __dict__.  On subsequent access, Python
    finds it in __dict__ first (because non-data descriptors
    have lower priority) and returns the cached value.

    This is a common pattern for expensive computations that
    you only want to run once.
    """

    def __init__(self, func):
        self.func = func
        self.attr_name = func.__name__

    def __get__(self, obj, objtype=None):
        if obj is None:
            return self
        # Compute the value
        value = self.func(obj)
        # Store in instance __dict__ -- next access will find
        # this directly, bypassing the descriptor entirely.
        setattr(obj, self.attr_name, value)
        return value


class DataAnalyzer:
    """Example: expensive computation cached with LazyProperty."""

    def __init__(self, data):
        self._data = data

    @LazyProperty
    def statistics(self):
        """Computed only once, then cached."""
        print("  (computing statistics...)")
        n = len(self._data)
        mean = sum(self._data) / n
        variance = sum((x - mean) ** 2 for x in self._data) / n
        return {
            "count": n,
            "mean": round(mean, 2),
            "variance": round(variance, 2),
            "min": min(self._data),
            "max": max(self._data),
        }


print("LazyProperty (non-data descriptor):")
analyzer = DataAnalyzer([10, 20, 30, 40, 50, 60, 70, 80, 90, 100])
print(f"  First access: {analyzer.statistics}")   # computes
print(f"  Second access: {analyzer.statistics}")   # cached!
print()


# =============================================================
# 3 - Metaclasses -- Classes That Create Classes
# =============================================================
# A metaclass is a "class of a class" -- it controls how classes
# themselves are created.  This is advanced and rarely needed.
#
# NORMAL:  MyClass()  creates an INSTANCE of MyClass.
# META:    type()     creates a CLASS.  type is the default metaclass.
#
# HOW CLASS CREATION WORKS:
#   1. Python reads the class body
#   2. Python calls metaclass(name, bases, namespace)
#   3. The metaclass creates and returns the class object
#
# WHEN TO USE METACLASSES:
#   - Registering classes automatically (plugin systems)
#   - Enforcing coding conventions (all methods must have docstrings)
#   - Singleton pattern
#   - ORM frameworks (like Django models)
#
# WHEN NOT TO USE METACLASSES:
#   - If a class decorator can do the job (simpler!)
#   - If __init_subclass__ can do the job (even simpler!)
#   - If you're not sure you need one (you probably don't)


# -------------------------------------------------------------
# 3.1 - Singleton Metaclass
# -------------------------------------------------------------
# The Singleton pattern ensures only ONE instance of a class
# exists.  A metaclass is one way to implement this.

class SingletonMeta(type):
    """Metaclass that makes a class a Singleton.

    A Singleton means: no matter how many times you call
    AppConfig(), you always get the SAME object back.

    HOW IT WORKS:
      type.__call__ is what runs when you do AppConfig().
      We override __call__ to check if an instance already
      exists.  If yes, return it.  If no, create one.
    """
    _instances = {}

    def __call__(cls, *args, **kwargs):
        if cls not in cls._instances:
            cls._instances[cls] = super().__call__(*args, **kwargs)
        return cls._instances[cls]


class AppConfig(metaclass=SingletonMeta):
    """Only one AppConfig instance can ever exist.

    This is useful for app-wide settings: you want every part
    of your code to see the same configuration.
    """

    def __init__(self):
        self.settings = {}

    def set(self, key, value):
        self.settings[key] = value

    def get(self, key, default=None):
        return self.settings.get(key, default)


# Both variables point to the SAME instance
config1 = AppConfig()
config2 = AppConfig()
config1.set("debug", True)

print(f"Singleton: same object? {config1 is config2}")   # True
print(f"config2 sees: {config2.settings}")               # {'debug': True}
print()


# -------------------------------------------------------------
# 3.2 - Registry Metaclass
# -------------------------------------------------------------
# Automatically registers every subclass in a central registry.
# This is useful for plugin systems where you want to discover
# all available implementations automatically.

class RegistryMeta(type):
    """Metaclass that auto-registers all subclasses.

    Every class created with this metaclass is automatically
    added to the registry dict, keyed by class name.
    """
    registry = {}

    def __new__(mcs, name, bases, namespace):
        cls = super().__new__(mcs, name, bases, namespace)
        # Don't register the base class itself
        if bases:
            mcs.registry[name.lower()] = cls
        return cls


class Plugin(metaclass=RegistryMeta):
    """Base class for plugins.  Subclasses are auto-registered."""

    def execute(self):
        raise NotImplementedError("Subclasses must implement execute()")


class EmailPlugin(Plugin):
    def execute(self):
        return "Sending email..."


class SMSPlugin(Plugin):
    def execute(self):
        return "Sending SMS..."


class PushPlugin(Plugin):
    def execute(self):
        return "Sending push notification..."


print("Registry metaclass:")
print(f"  Registered plugins: {list(RegistryMeta.registry.keys())}")
for name, plugin_cls in RegistryMeta.registry.items():
    plugin = plugin_cls()
    print(f"  {name}: {plugin.execute()}")
print()


# -------------------------------------------------------------
# 3.3 - When to Use Metaclasses vs Decorators
# -------------------------------------------------------------
# RULE OF THUMB:
#   1. First try a class decorator (simplest)
#   2. Then try __init_subclass__ (built-in hook)
#   3. Only use a metaclass if the above can't do the job
#
# Class decorators are simpler because they modify a class
# AFTER it's created.  Metaclasses control class creation itself.

# Example: class decorator (simpler alternative to metaclass)
def register_plugin(cls):
    """A class decorator that registers the class.

    This is SIMPLER than a metaclass and achieves the same
    goal for many use cases.
    """
    if not hasattr(register_plugin, "registry"):
        register_plugin.registry = {}
    register_plugin.registry[cls.__name__.lower()] = cls
    return cls


@register_plugin
class JsonFormatter:
    def format(self, data):
        return json.dumps(data)


@register_plugin
class XmlFormatter:
    def format(self, data):
        items = "".join(f"<{k}>{v}</{k}>" for k, v in data.items())
        return f"<data>{items}</data>"


print("Class decorator registry (simpler than metaclass):")
print(f"  Registered: {list(register_plugin.registry.keys())}")
for name, fmt_cls in register_plugin.registry.items():
    fmt = fmt_cls()
    print(f"  {name}: {fmt.format({'key': 'value'})}")
print()


# Example: __init_subclass__ (even simpler for many cases)
class Animal:
    """Uses __init_subclass__ to auto-register subclasses.

    __init_subclass__ is called every time a subclass is created.
    No metaclass needed!  This was added in Python 3.6.
    """
    _registry = {}

    def __init_subclass__(cls, sound=None, **kwargs):
        super().__init_subclass__(**kwargs)
        if sound is not None:
            cls._sound = sound
            Animal._registry[cls.__name__.lower()] = cls

    def speak(self):
        return getattr(self, "_sound", "...")


class Dog(Animal, sound="Woof!"):
    pass


class Cat(Animal, sound="Meow!"):
    pass


class Bird(Animal, sound="Tweet!"):
    pass


print("__init_subclass__ registry (simplest approach):")
print(f"  Registered: {list(Animal._registry.keys())}")
for name, animal_cls in Animal._registry.items():
    print(f"  {name}: {animal_cls().speak()}")
print()


# =============================================================
#  SUMMARY: CHOOSING THE RIGHT TOOL
# =============================================================
#
# NEED                          | USE
# ----------------------------- | ---------------------------
# Add behaviour to many classes | Mixin
# Reusable attribute validation | Descriptor
# Auto-register subclasses      | __init_subclass__ or metaclass
# Enforce class structure       | Metaclass or ABC
# Modify a class after creation | Class decorator
# Singleton pattern             | Metaclass or module-level instance
#
# START SIMPLE, escalate only if needed:
#   function -> decorator -> mixin -> descriptor -> metaclass


# =============================================================
#  EXERCISES
# =============================================================
"""
EXERCISE 1 - Mixin: Auditable Data Objects
-------------------------------------------
Create the following mixins:
  - TimestampMixin: adds created_at and updated_at attributes.
    created_at is set once on first access, updated_at changes
    on every attribute modification (override __setattr__).
  - VersionMixin: tracks how many times the object has been
    modified.  Provides version() -> int.
  - DiffMixin: tracks changes to attributes.
    Provides get_changes() -> list of (attr, old_val, new_val).

Create an AuditableUser(TimestampMixin, VersionMixin, DiffMixin)
class with name, email, role.  Demonstrate:
  1. Create a user, check timestamps
  2. Modify the user several times
  3. Print the version number
  4. Print the full change history


EXERCISE 2 - Descriptor: Form Validation System
------------------------------------------------
Create these descriptors:
  - StringField(min_length, max_length) -- validates string length
  - EmailField() -- validates email format (must contain @ and .)
  - IntegerField(min_val, max_val) -- validates integer range
  - ChoiceField(choices) -- value must be in the choices list

Create a RegistrationForm class using these descriptors:
  username = StringField(min_length=3, max_length=20)
  email = EmailField()
  age = IntegerField(min_val=13, max_val=120)
  role = ChoiceField(choices=["user", "admin", "moderator"])

Test with valid and invalid data, showing descriptive error
messages for each validation failure.


EXERCISE 3 - Observable Mixin: Spreadsheet Cells
-------------------------------------------------
Create a Cell class using ObservableMixin with:
  - A value property that emits "value_changed" when modified
  - A formula system: Cell can depend on other cells
    e.g., cell_c.formula = lambda: cell_a.value + cell_b.value
  - When a cell changes, dependent cells auto-recalculate

Create a mini-spreadsheet:
  A1 = 10, B1 = 20, C1 = A1 + B1 (formula)
  When you change A1 to 30, C1 should auto-update to 50.


EXERCISE 4 - Metaclass: ORM-Style Model
----------------------------------------
Create a metaclass ModelMeta that:
  1. Auto-collects all Field descriptors from the class body
  2. Generates a __init__ that accepts those fields as kwargs
  3. Generates __repr__ showing all field values
  4. Adds a save() method that prints the SQL INSERT statement
  5. Adds a class method create_table() that prints CREATE TABLE SQL

Create Field descriptors: IntField, StringField, BoolField.

Create a model:
  class User(Model):
      id = IntField(primary_key=True)
      name = StringField(max_length=100)
      email = StringField(max_length=200)
      active = BoolField(default=True)

  User.create_table()  -> prints CREATE TABLE SQL
  user = User(id=1, name="Alice", email="a@b.com")
  user.save()  -> prints INSERT SQL


EXERCISE 5 - Combined: Plugin System
-------------------------------------
Build a complete plugin system using mixins, descriptors, and
a registry metaclass:

  1. PluginMeta (metaclass): auto-registers all plugin subclasses
  2. ConfigurableMixin: allows plugins to declare config options
     using a Config descriptor that validates types
  3. LifecycleMixin: provides setup() and teardown() hooks
  4. LoggableMixin: provides structured logging

Create base class: Plugin(metaclass=PluginMeta)
Create 3 plugins:
  - DatabasePlugin(config: host, port, dbname)
  - CachePlugin(config: backend, ttl)
  - AuthPlugin(config: provider, secret_key)

Demonstrate:
  - All plugins auto-discovered via registry
  - Each plugin configured, set up, used, and torn down
  - Logging at each lifecycle stage
"""
