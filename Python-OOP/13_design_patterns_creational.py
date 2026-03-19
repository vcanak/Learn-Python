"""
Creational Design Patterns
===========================

This module covers design patterns that control object
creation processes with detailed examples.

Contents:
    1. What Are Design Patterns?
    2. Factory Method
    3. Abstract Factory
    4. Builder
    5. Singleton
    6. Prototype
    7. Exercises
"""

import copy
import threading
from abc import ABC, abstractmethod
from typing import Dict, List, Optional


# ============================================================
# SECTION 1: What Are Design Patterns?
# ============================================================

print("=" * 60)
print("SECTION 1: What Are Design Patterns?")
print("=" * 60)

# Real Life Analogy:
# -------------------------
# An architect doesn't invent everything from scratch when
# drawing a building. They use PROVEN TEMPLATES like
# "French balcony", "open kitchen", "penthouse apartment".
#
# In software, design patterns are PROVEN SOLUTIONS to
# problems that are encountered repeatedly.

# History:
# ---------
# In 1994, four authors (Erich Gamma, Richard Helm,
# Ralph Johnson, John Vlissides — "Gang of Four") published
# 23 design patterns in the book "Design Patterns".
#
# These patterns are divided into 3 categories:
#
# 1. CREATIONAL:
#    Controls HOW objects are created.
#    -> Factory, Abstract Factory, Builder, Singleton, Prototype
#
# 2. STRUCTURAL:
#    Defines HOW objects are composed.
#    -> Adapter, Decorator, Facade, Proxy, Composite, Bridge,
#       Flyweight
#
# 3. BEHAVIORAL:
#    Determines HOW objects communicate.
#    -> Observer, Strategy, Command, Iterator, State, Template...

print("""
Design Pattern Categories:
+-- Creational <-- THIS MODULE
|   +-- Factory Method
|   +-- Abstract Factory
|   +-- Builder
|   +-- Singleton
|   +-- Prototype
+-- Structural  <-- Next module
+-- Behavioral
""")


# ============================================================
# SECTION 2: Factory Method
# ============================================================

print("=" * 60)
print("SECTION 2: Factory Method")
print("=" * 60)

# Real Life Analogy:
# -------------------------
# In a restaurant, you order "a drink". The waiter asks:
# "Tea, coffee, or juice?" You choose, the waiter goes
# to the kitchen and has it prepared FOR you.
#
# You DON'T KNOW how the tea is brewed or the coffee
# is made. You just say "I want tea".
#
# Factory Method is exactly this: It delegates object
# creation to subclasses. It asks "What type do you want?"
# and that type gets created.

# --- Simple Factory (Function-based) ---

print("\n--- Simple Factory ---")


class Document(ABC):
    """Abstract document class."""
    @abstractmethod
    def create(self) -> str:
        pass

    @abstractmethod
    def save(self, content: str):
        pass


class PdfDocument(Document):
    def create(self) -> str:
        return "Empty PDF document created."

    def save(self, content: str):
        print(f"[PDF] '{content}' saved.")


class WordDocument(Document):
    def create(self) -> str:
        return "Empty Word document created."

    def save(self, content: str):
        print(f"[WORD] '{content}' saved.")


class ExcelDocument(Document):
    def create(self) -> str:
        return "Empty Excel spreadsheet created."

    def save(self, content: str):
        print(f"[EXCEL] '{content}' saved.")


# Simple Factory: A function creates objects based on type
def create_document(doc_type: str) -> Document:
    """
    Simple Factory function.
    Returns the appropriate document object based on type.
    """
    factories = {
        "pdf": PdfDocument,
        "word": WordDocument,
        "excel": ExcelDocument,
    }
    if doc_type not in factories:
        supported = ", ".join(factories.keys())
        raise ValueError(
            f"Unsupported type: '{doc_type}'. "
            f"Supported: {supported}"
        )
    return factories[doc_type]()


# Usage
for doc_type in ["pdf", "word", "excel"]:
    document = create_document(doc_type)
    print(document.create())
    document.save(f"Example {doc_type} content")

# --- Factory Method (Class-based) ---

print("\n--- Factory Method (Class-Based) ---")


class ReportCreator(ABC):
    """
    Factory Method pattern.
    Subclasses decide which report type to create.
    """
    @abstractmethod
    def _create_report(self) -> Document:
        """Factory Method: Subclass overrides this."""
        pass

    def prepare_report(self, title: str, content: str):
        """
        Template Method: Process is the same, type varies.
        """
        document = self._create_report()  # Factory Method call
        print(f"\nPreparing report: '{title}'")
        print(f"  -> {document.create()}")
        document.save(f"{title}: {content}")
        return document


class PdfReportCreator(ReportCreator):
    def _create_report(self) -> Document:
        return PdfDocument()


class ExcelReportCreator(ReportCreator):
    def _create_report(self) -> Document:
        return ExcelDocument()


# Usage
pdf_creator = PdfReportCreator()
pdf_creator.prepare_report("Sales Report", "Q1 data")

excel_creator = ExcelReportCreator()
excel_creator.prepare_report("Budget Table", "2026 budget")


# ============================================================
# SECTION 3: Abstract Factory
# ============================================================

print("\n" + "=" * 60)
print("SECTION 3: Abstract Factory")
print("=" * 60)

# Real Life Analogy:
# -------------------------
# You walk into a furniture store. You want a "modern set"
# or a "classic set".
#
# Modern set: modern sofa + modern table + modern chair
# Classic set: classic sofa + classic table + classic chair
#
# Each set is consistent WITHIN ITSELF. You wouldn't put
# a classic table next to a modern sofa — it looks terrible!
#
# Abstract Factory creates RELATED object FAMILIES and
# guarantees consistency between families.

print("\n--- Abstract Factory: UI Theme Example ---")


# Abstract products
class Button(ABC):
    @abstractmethod
    def click(self):
        pass

    @abstractmethod
    def render(self) -> str:
        pass


class Menu(ABC):
    @abstractmethod
    def open(self):
        pass

    @abstractmethod
    def render(self) -> str:
        pass


class InputPanel(ABC):
    @abstractmethod
    def render(self) -> str:
        pass


# Dark Theme Family
class DarkButton(Button):
    def click(self):
        print("  [Dark Button clicked]")

    def render(self) -> str:
        return "[##  SAVE  ##]"  # Dark theme style


class DarkMenu(Menu):
    def open(self):
        print("  [Dark Menu opened]")

    def render(self) -> str:
        return "===[ MENU ]===\n  | File |\n  | Edit |"


class DarkInputPanel(InputPanel):
    def render(self) -> str:
        return "[________Dark Input________]"


# Light Theme Family
class LightButton(Button):
    def click(self):
        print("  [Light Button clicked]")

    def render(self) -> str:
        return "(  SAVE  )"  # Light theme style


class LightMenu(Menu):
    def open(self):
        print("  [Light Menu opened]")

    def render(self) -> str:
        return "---( MENU )---\n  | File |\n  | Edit |"


class LightInputPanel(InputPanel):
    def render(self) -> str:
        return "(________Light Input________)"


# Abstract Factory
class UIFactory(ABC):
    """Abstract Factory: Creates all components for a theme."""
    @abstractmethod
    def create_button(self) -> Button:
        pass

    @abstractmethod
    def create_menu(self) -> Menu:
        pass

    @abstractmethod
    def create_input_panel(self) -> InputPanel:
        pass


class DarkThemeFactory(UIFactory):
    def create_button(self) -> Button:
        return DarkButton()

    def create_menu(self) -> Menu:
        return DarkMenu()

    def create_input_panel(self) -> InputPanel:
        return DarkInputPanel()


class LightThemeFactory(UIFactory):
    def create_button(self) -> Button:
        return LightButton()

    def create_menu(self) -> Menu:
        return LightMenu()

    def create_input_panel(self) -> InputPanel:
        return LightInputPanel()


# Client code — does NOT know which theme is used
def create_application(factory: UIFactory):
    """
    This function doesn't know which theme is being used.
    It only uses the components provided by the factory.
    """
    button = factory.create_button()
    menu = factory.create_menu()
    input_panel = factory.create_input_panel()

    print(f"\n  Menu: {menu.render()}")
    print(f"  Input: {input_panel.render()}")
    print(f"  Button: {button.render()}")
    button.click()
    menu.open()


# Theme selection — typically comes from config
print("\n>> DARK THEME:")
create_application(DarkThemeFactory())

print("\n>> LIGHT THEME:")
create_application(LightThemeFactory())


# ============================================================
# SECTION 4: Builder
# ============================================================

print("\n" + "=" * 60)
print("SECTION 4: Builder")
print("=" * 60)

# Real Life Analogy:
# -------------------------
# You're ordering a pizza:
#   1. Choose dough (thin / thick)
#   2. Choose sauce (tomato / barbecue)
#   3. Choose cheese (mozzarella / cheddar)
#   4. Add toppings (mushroom, pepper, olive...)
#
# Each step is OPTIONAL and done IN ORDER.
# At the end you say "Bake!" and the pizza is ready.
#
# The Builder pattern constructs complex objects STEP BY STEP.

# --- Example 1: Pizza Builder ---

print("\n--- Builder: Pizza Example ---")


class Pizza:
    """Complex object: Pizza."""
    def __init__(self):
        self.dough: Optional[str] = None
        self.sauce: Optional[str] = None
        self.cheese: Optional[str] = None
        self.toppings: List[str] = []
        self.size: str = "Medium"

    def __str__(self):
        topping_str = ", ".join(self.toppings) or "Plain"
        return (
            f"Pizza({self.size}): {self.dough} dough, "
            f"{self.sauce} sauce, {self.cheese} cheese, "
            f"Toppings: [{topping_str}]"
        )


class PizzaBuilder:
    """
    Builder: Constructs the pizza step by step.
    Supports method chaining (fluent interface).
    """
    def __init__(self):
        self._pizza = Pizza()

    def dough(self, kind: str) -> "PizzaBuilder":
        self._pizza.dough = kind
        return self  # Return self for method chaining

    def sauce(self, kind: str) -> "PizzaBuilder":
        self._pizza.sauce = kind
        return self

    def cheese(self, kind: str) -> "PizzaBuilder":
        self._pizza.cheese = kind
        return self

    def add_topping(self, topping: str) -> "PizzaBuilder":
        self._pizza.toppings.append(topping)
        return self

    def size(self, size: str) -> "PizzaBuilder":
        self._pizza.size = size
        return self

    def build(self) -> Pizza:
        """Final step: Return the pizza and reset the builder."""
        pizza = self._pizza
        self._pizza = Pizza()  # Reset for a new pizza
        return pizza


# Creating a pizza with method chaining
pizza1 = (
    PizzaBuilder()
    .size("Large")
    .dough("Thin")
    .sauce("Tomato")
    .cheese("Mozzarella")
    .add_topping("Mushroom")
    .add_topping("Pepper")
    .add_topping("Olive")
    .build()
)
print(pizza1)

# A simpler pizza
pizza2 = (
    PizzaBuilder()
    .dough("Thick")
    .sauce("Barbecue")
    .cheese("Cheddar")
    .build()
)
print(pizza2)


# --- Director (Optional) ---

class PizzaDirector:
    """
    Director: Knows predefined recipes.
    Tells the builder what to do step by step.
    """
    def __init__(self, builder: PizzaBuilder):
        self._builder = builder

    def margherita(self) -> Pizza:
        """Classic Margherita recipe."""
        return (
            self._builder
            .size("Medium")
            .dough("Thin")
            .sauce("Tomato")
            .cheese("Mozzarella")
            .add_topping("Basil")
            .build()
        )

    def mixed(self) -> Pizza:
        """Mixed pizza recipe."""
        return (
            self._builder
            .size("Large")
            .dough("Thick")
            .sauce("Tomato")
            .cheese("Mozzarella")
            .add_topping("Pepperoni")
            .add_topping("Mushroom")
            .add_topping("Pepper")
            .add_topping("Corn")
            .add_topping("Olive")
            .build()
        )


print("\n--- Director: Predefined Recipes ---")
director = PizzaDirector(PizzaBuilder())
print(f"Margherita: {director.margherita()}")
print(f"Mixed:      {director.mixed()}")


# --- Example 2: SQL Query Builder ---

print("\n--- Builder: SQL Query Example ---")


class QueryBuilder:
    """SQL query builder (Builder pattern)."""
    def __init__(self):
        self._table: Optional[str] = None
        self._columns: List[str] = ["*"]
        self._conditions: List[str] = []
        self._order_by: Optional[str] = None
        self._limit: Optional[int] = None

    def from_table(self, table: str) -> "QueryBuilder":
        self._table = table
        return self

    def select(self, *columns: str) -> "QueryBuilder":
        self._columns = list(columns)
        return self

    def where(self, condition: str) -> "QueryBuilder":
        self._conditions.append(condition)
        return self

    def order_by(self, column: str,
                 descending: bool = False) -> "QueryBuilder":
        direction = "DESC" if descending else "ASC"
        self._order_by = f"{column} {direction}"
        return self

    def limit(self, count: int) -> "QueryBuilder":
        self._limit = count
        return self

    def build(self) -> str:
        """Builds the SQL query as a string."""
        if not self._table:
            raise ValueError("Table not specified!")

        col_str = ", ".join(self._columns)
        query = f"SELECT {col_str} FROM {self._table}"

        if self._conditions:
            cond_str = " AND ".join(self._conditions)
            query += f" WHERE {cond_str}"

        if self._order_by:
            query += f" ORDER BY {self._order_by}"

        if self._limit is not None:
            query += f" LIMIT {self._limit}"

        return query + ";"


# Build a complex query step by step
query = (
    QueryBuilder()
    .from_table("users")
    .select("name", "email", "registration_date")
    .where("age > 18")
    .where("city = 'Istanbul'")
    .order_by("registration_date", descending=True)
    .limit(10)
    .build()
)
print(f"Query: {query}")

# Simple query
simple_query = (
    QueryBuilder()
    .from_table("products")
    .build()
)
print(f"Simple: {simple_query}")


# ============================================================
# SECTION 5: Singleton
# ============================================================

print("\n" + "=" * 60)
print("SECTION 5: Singleton")
print("=" * 60)

# Real Life Analogy:
# -------------------------
# A country has ONE president. There can't be two.
# Whoever asks "who is the president?" sees the SAME person.
#
# Singleton: Only ONE object can be created from a class.
# The same object is accessed everywhere.

# --- Method 1: Singleton with __new__ ---

print("\n--- Singleton: with __new__ ---")


class Singleton:
    """
    Creating a Singleton by overriding __new__.
    __new__ is called when the object is CREATED (before __init__).
    """
    _instance = None

    def __new__(cls, *args, **kwargs):
        if cls._instance is None:
            cls._instance = super().__new__(cls)
        return cls._instance

    def __init__(self, value=None):
        # NOTE: __init__ is called every time!
        if value is not None:
            self.value = value


s1 = Singleton("first")
s2 = Singleton("second")

print(f"s1 is s2: {s1 is s2}")           # True — same object!
print(f"s1.value: {s1.value}")            # 'second' (last init)
print(f"id(s1) == id(s2): {id(s1) == id(s2)}")


# --- Method 2: Singleton with Metaclass ---

print("\n--- Singleton: with Metaclass ---")


class SingletonMeta(type):
    """
    Singleton metaclass.
    Holds a separate instance for each class.
    """
    _instances: Dict = {}

    def __call__(cls, *args, **kwargs):
        if cls not in cls._instances:
            instance = super().__call__(*args, **kwargs)
            cls._instances[cls] = instance
        return cls._instances[cls]


class Settings(metaclass=SingletonMeta):
    """Application settings — only one across the entire app."""
    def __init__(self):
        self._settings: Dict[str, str] = {}

    def set(self, key: str, value: str):
        self._settings[key] = value

    def get(self, key: str, default: str = "") -> str:
        return self._settings.get(key, default)

    def all(self) -> Dict[str, str]:
        return self._settings.copy()


# Same Settings object everywhere
s1 = Settings()
s1.set("theme", "dark")
s1.set("language", "en")

s2 = Settings()  # Not a new object, the SAME object!
print(f"s1 is s2: {s1 is s2}")
print(f"s2 theme: {s2.get('theme')}")
print(f"s2 all settings: {s2.all()}")


# --- Method 3: Singleton with Decorator ---

print("\n--- Singleton: with Decorator ---")


def singleton(cls):
    """Decorator that makes a class a Singleton."""
    instances = {}

    def get_instance(*args, **kwargs):
        if cls not in instances:
            instances[cls] = cls(*args, **kwargs)
        return instances[cls]

    return get_instance


@singleton
class LogManager:
    """Log manager — only one across the entire app."""
    def __init__(self):
        self._logs: List[str] = []

    def log(self, message: str):
        self._logs.append(message)
        print(f"  [LOG] {message}")

    def all_logs(self) -> List[str]:
        return self._logs.copy()


log1 = LogManager()
log1.log("Application started")
log1.log("User logged in")

log2 = LogManager()  # Same object!
log2.log("Data saved")

print(f"log1 is log2: {log1 is log2}")
print(f"Total log count: {len(log2.all_logs())}")


# --- Thread-Safe Singleton ---

print("\n--- Thread-Safe Singleton ---")


class ThreadSafeSingleton:
    """
    Singleton safe for multi-threaded environments.
    Uses a Lock to prevent two threads from creating
    an object at the same time.
    """
    _instance = None
    _lock = threading.Lock()

    def __new__(cls, *args, **kwargs):
        if cls._instance is None:
            with cls._lock:  # Only one thread can enter
                # Double-checked locking
                if cls._instance is None:
                    cls._instance = super().__new__(cls)
        return cls._instance

    def __init__(self):
        self.data = "Thread-safe data"


ts1 = ThreadSafeSingleton()
ts2 = ThreadSafeSingleton()
print(f"Thread-safe: ts1 is ts2 = {ts1 is ts2}")


# --- WHY IS SINGLETON CONTROVERSIAL? ---

print("\n--- Singleton Controversies ---")
print("""
Why Is Singleton Controversial?
1. GLOBAL STATE: Mutable state accessible from everywhere
   -> Makes it hard to follow the program flow.

2. TESTING DIFFICULTY: Hard to mock a Singleton.
   -> Tests become interdependent.

3. HIDDEN DEPENDENCY: The class's dependency on the Singleton
   is not visible from the constructor.
   -> "Magical" dependencies emerge.

ALTERNATIVES:
- Module-level instance: In Python, modules are already singletons!
  Write 'settings = Settings()' in settings.py, import everywhere.

- Dependency Injection: Pass the object from outside.
  class Service:
      def __init__(self, settings):  # Passed from outside
          self.settings = settings
""")


# ============================================================
# SECTION 6: Prototype
# ============================================================

print("=" * 60)
print("SECTION 6: Prototype")
print("=" * 60)

# Real Life Analogy:
# -------------------------
# You have a document template. For each new report, you
# take a COPY of this template and make changes on it.
# You don't create from scratch each time.
#
# Prototype: Creating a new object by COPYING an existing one.

print("\n--- Prototype: copy and deepcopy ---")


class Address:
    def __init__(self, city: str, district: str, street: str):
        self.city = city
        self.district = district
        self.street = street

    def __str__(self):
        return f"{self.street}, {self.district}/{self.city}"


class EmployeePrototype:
    """Employee that can be cloned using the Prototype pattern."""
    def __init__(self, name: str, department: str,
                 address: Address):
        self.name = name
        self.department = department
        self.address = address
        self.skills: List[str] = []

    def clone(self) -> "EmployeePrototype":
        """
        Clone using deep copy.
        Nested objects (address, skills) are also copied.
        """
        return copy.deepcopy(self)

    def __str__(self):
        skill_str = ", ".join(self.skills) or "None"
        return (
            f"{self.name} ({self.department}) - "
            f"Address: {self.address} - "
            f"Skills: [{skill_str}]"
        )


# Create a template employee
template = EmployeePrototype(
    name="Template",
    department="Engineering",
    address=Address("Istanbul", "Kadikoy", "Moda Ave.")
)
template.skills = ["Python", "SQL"]

# Create copies from the template
ali = template.clone()
ali.name = "Ali"
ali.skills.append("Docker")

ayse = template.clone()
ayse.name = "Ayse"
ayse.address.city = "Ankara"  # Deep copy — doesn't affect template!
ayse.skills.append("React")

print(f"Template: {template}")
print(f"Ali:      {ali}")
print(f"Ayse:     {ayse}")

# Important: The template didn't change! Because we used deepcopy.
# If we had used copy.copy() (shallow copy), the address object
# would be SHARED and Ayse's change would also affect the template.


# --- copy vs deepcopy difference ---

print("\n--- Shallow Copy vs Deep Copy ---")


class ListContainer:
    def __init__(self, values):
        self.values = values

    def __repr__(self):
        return f"Container({self.values})"


original = ListContainer([1, 2, 3])

shallow = copy.copy(original)       # Shallow copy
deep = copy.deepcopy(original)      # Deep copy

# Add an element to the original
original.values.append(999)

print(f"Original:     {original}")
print(f"Shallow copy: {shallow}")   # 999 IS VISIBLE!
print(f"Deep copy:    {deep}")      # 999 IS NOT VISIBLE!


# --- Prototype Registry ---

print("\n--- Prototype Registry ---")


class PrototypeRegistry:
    """
    Stores prototypes by name.
    Clones and returns them on request.
    """
    def __init__(self):
        self._prototypes: Dict[str, EmployeePrototype] = {}

    def register(self, key: str, prototype: EmployeePrototype):
        self._prototypes[key] = prototype

    def create(self, key: str) -> EmployeePrototype:
        prototype = self._prototypes.get(key)
        if prototype is None:
            raise KeyError(
                f"No prototype found with name '{key}'!"
            )
        return prototype.clone()

    def list_all(self) -> List[str]:
        return list(self._prototypes.keys())


# Create the registry
registry = PrototypeRegistry()

# Register templates
engineer_template = EmployeePrototype(
    "Template", "Engineering",
    Address("Istanbul", "Atasehir", "Technology Ave.")
)
engineer_template.skills = ["Python", "Git"]

marketing_template = EmployeePrototype(
    "Template", "Marketing",
    Address("Istanbul", "Besiktas", "Ad Street")
)
marketing_template.skills = ["SEO", "Analytics"]

registry.register("engineer", engineer_template)
registry.register("marketer", marketing_template)

# Create new employees from templates
new_eng = registry.create("engineer")
new_eng.name = "Mehmet"
new_eng.skills.append("Kubernetes")

new_mkt = registry.create("marketer")
new_mkt.name = "Zeynep"

print(f"Available templates: {registry.list_all()}")
print(f"New engineer: {new_eng}")
print(f"New marketer: {new_mkt}")
print(f"Template unchanged: {engineer_template}")


# ============================================================
# TABLE: Comparison of Creational Patterns
# ============================================================

print("\n" + "=" * 60)
print("COMPARISON OF CREATIONAL PATTERNS")
print("=" * 60)

table = """
+-----------------+---------------------------------+------------------+
| Pattern         | When To Use?                    | Key Feature      |
+-----------------+---------------------------------+------------------+
| Factory Method  | Type to create may vary         | Subclass decides |
|                 |                                 |                  |
+-----------------+---------------------------------+------------------+
| Abstract Factory| Related object families         | Family consistency|
+-----------------+---------------------------------+------------------+
| Builder         | Complex object, many parameters | Step-by-step     |
|                 |                                 | construction     |
+-----------------+---------------------------------+------------------+
| Singleton       | Single instance needed          | Global access    |
|                 |                                 | (use carefully)  |
+-----------------+---------------------------------+------------------+
| Prototype       | Copying is more efficient       | clone/deepcopy   |
+-----------------+---------------------------------+------------------+
"""
print(table)


# ============================================================
# EXERCISES
# ============================================================

print("=" * 60)
print("EXERCISES")
print("=" * 60)

print("""
EXERCISE 1: Factory Method — Shape Factory
----------------------------------------------
Create a ShapeFactory:
- Circle, Square, Triangle classes (each with a calculate_area method)
- A factory function: takes "circle", "square", "triangle" and
  returns the appropriate object
- Calculate and print the area for each shape

EXERCISE 2: Abstract Factory — Meal Set
--------------------------------------------
Create a MealFactory:
- TurkishCuisine: Soup->Lentil, MainDish->Kebab, Dessert->Baklava
- ItalianCuisine: Soup->Minestrone, MainDish->Pizza,
  Dessert->Tiramisu
- prepare_meal(factory) function: Gets 3 dishes from the factory
  and prints them. Doesn't know which cuisine it is.

EXERCISE 3: Builder — Computer Assembly
-------------------------------------------
Create a ComputerBuilder:
- CPU, RAM, SSD, GPU, monitor, keyboard components
- Should support method chaining
- A Director class: should know predefined configurations
  like gaming_computer() and office_computer()

EXERCISE 4: Singleton — Database Connection
------------------------------------------------
Create a DatabaseConnection Singleton class:
- connect(host, port) method
- execute_query(sql) method
- close() method
- When assigned to two different variables, should be the same object
- Test: c1 = DB(), c2 = DB(), c1 is c2 -> True

EXERCISE 5: Prototype — Game Character
-----------------------------------------
Create a GameCharacter class (name, character_class, level,
inventory list, stats dict).
- clone() method using deepcopy
- Create a "template" character, then clone it to create
  3 different characters. Modify each one's inventory.
- Verify that the template hasn't changed.
""")


# ============================================================
# CONCLUSION
# ============================================================

print("=" * 60)
print("MODULE SUMMARY")
print("=" * 60)
print("""
Creational Design Patterns — control the object creation process,
making your code more flexible, maintainable and testable.

- Factory Method: "What type should I create?" decided by subclass.
- Abstract Factory: Related object families created consistently.
- Builder: Complex objects constructed step by step.
- Singleton: Single instance — use carefully.
- Prototype: Create a new object by copying an existing one.

Next module: Structural Design Patterns
""")
