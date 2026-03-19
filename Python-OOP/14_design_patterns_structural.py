"""
Structural Design Patterns
===========================

This module covers Structural Design Patterns in extreme detail.
Structural patterns deal with how classes and objects are composed
to form larger structures. They help ensure that when parts of a
system change, the entire structure does not need to change.

These patterns focus on:
  - Making incompatible interfaces work together
  - Adding new behavior to objects without modifying them
  - Simplifying complex subsystems
  - Controlling access to objects
  - Building tree-like hierarchical structures

Contents:
    1. Adapter (Object Adapter + Class Adapter)
    2. Decorator Pattern (NOT Python @decorator)
    3. Facade
    4. Proxy (Virtual, Protection, Logging)
    5. Composite
    6. Bridge (brief)
    7. Exercises
"""

import re
import time
from abc import ABC, abstractmethod
from typing import Dict, List, Optional


# ============================================================
# SECTION 1: ADAPTER PATTERN
# ============================================================

print("=" * 70)
print("SECTION 1: ADAPTER PATTERN")
print("=" * 70)

# ---------------------------------------------------------------
# THE PROBLEM:
# ---------------------------------------------------------------
# You have two systems that need to work together, but their
# interfaces are INCOMPATIBLE. You cannot modify either system
# (one might be a third-party library, the other your own code).
#
# You need a "translator" in between.
#
# ---------------------------------------------------------------
# REAL-WORLD ANALOGY: Travel Power Adapter
# ---------------------------------------------------------------
# Imagine you are travelling from the US to Europe.
# Your laptop charger has a flat two-prong plug (US Type A).
# European wall outlets have round two-pin sockets (Type C/F).
#
# The ELECTRICITY is the same — your laptop needs 220V AC and
# the outlet provides 220V AC. The PLUG SHAPE is different.
#
# What do you do? You buy a TRAVEL POWER ADAPTER.
# The adapter has:
#   - One side that ACCEPTS your US plug (old interface)
#   - Other side that FITS the European socket (new interface)
#
# It does NOT change the electricity. It only makes the two
# incompatible physical shapes work together.
#
# In code, the Adapter pattern does exactly this: it wraps an
# object with an incompatible interface and exposes a compatible
# one, WITHOUT changing the original object.
# ---------------------------------------------------------------

# --- Scenario: Legacy XML system + Modern JSON system ---

print("\n--- Adapter: XML System -> JSON System ---")
print("Problem: Old system speaks XML, new system expects JSON.")
print("Solution: An Adapter bridges them.\n")


# Old (legacy) system: produces and consumes XML
class LegacyXMLService:
    """
    A legacy system that works with XML format.
    We CANNOT modify this class (imagine it is a third-party
    library or an old microservice).
    """

    def get_xml_data(self) -> str:
        """Returns user data as an XML string."""
        return (
            "<user>"
            "<name>Alice Johnson</name>"
            "<age>30</age>"
            "<city>New York</city>"
            "</user>"
        )

    def send_xml_data(self, xml_str: str) -> None:
        """Accepts data in XML format and processes it."""
        print(f"  [XML Service] Received: {xml_str[:60]}...")


# New (modern) system: works with JSON (Python dicts)
class ModernJSONClient:
    """
    Our new system that expects data as Python dicts (JSON).
    """

    def process_data(self, json_data: dict) -> None:
        """Processes a JSON (dict) payload."""
        print(f"  [JSON Client] Processing: {json_data}")

    def display_data(self, json_data: dict) -> None:
        """Displays JSON data in a readable format."""
        for key, value in json_data.items():
            print(f"    {key}: {value}")


# ---------------------------------------------------------------
# THE PROBLEM IN ACTION:
# The old system returns XML. The new system expects dicts.
# We cannot change either system. We need a bridge.
# ---------------------------------------------------------------

# Helper: simple XML parser (for demonstration purposes only;
# in production code, use xml.etree.ElementTree)
def simple_xml_to_dict(xml_str: str) -> dict:
    """Parse a flat XML string into a dict using regex."""
    result = {}
    tags = re.findall(r'<(\w+)>([^<]+)</\1>', xml_str)
    for key, value in tags:
        result[key] = value
    return result


def dict_to_simple_xml(data: dict, root: str = "data") -> str:
    """Convert a dict to a simple XML string."""
    inner = "".join(f"<{k}>{v}</{k}>" for k, v in data.items())
    return f"<{root}>{inner}</{root}>"


# ---------------------------------------------------------------
# OBJECT ADAPTER (uses Composition — PREFERRED approach)
# ---------------------------------------------------------------
# The adapter HOLDS a reference to the old service (composition)
# and translates calls between the two interfaces.
# ---------------------------------------------------------------

class XMLToJSONObjectAdapter:
    """
    Object Adapter: bridges LegacyXMLService -> ModernJSONClient
    interface using COMPOSITION.

    This adapter CONTAINS the legacy service and provides
    JSON-compatible methods that the modern client expects.

    Why 'Object Adapter'?
      - It wraps an OBJECT (instance) of the adaptee.
      - More flexible: can adapt any subclass of the adaptee.
      - Follows 'favor composition over inheritance'.
    """

    def __init__(self, legacy_service: LegacyXMLService):
        self._legacy = legacy_service  # composition

    def get_json_data(self) -> dict:
        """Fetch data from legacy XML service, return as dict."""
        xml_data = self._legacy.get_xml_data()
        json_data = simple_xml_to_dict(xml_data)
        return json_data

    def send_json_data(self, json_data: dict) -> None:
        """Accept dict, convert to XML, send to legacy service."""
        xml_str = dict_to_simple_xml(json_data, "user")
        self._legacy.send_xml_data(xml_str)


# Usage: the modern client never touches XML directly
legacy = LegacyXMLService()
adapter = XMLToJSONObjectAdapter(legacy)
client = ModernJSONClient()

# Read data through the adapter (XML -> JSON)
json_data = adapter.get_json_data()
print("Data fetched through adapter (XML converted to JSON):")
client.display_data(json_data)

# Send data through the adapter (JSON -> XML)
new_data = {"name": "Bob Smith", "age": "25", "city": "London"}
adapter.send_json_data(new_data)

# ---------------------------------------------------------------
# CLASS ADAPTER (uses Inheritance)
# ---------------------------------------------------------------
# The adapter INHERITS from the adaptee class.
# In languages with single inheritance this is limiting, but
# Python supports multiple inheritance so it is technically
# possible. However, Object Adapter is generally preferred.
# ---------------------------------------------------------------

print("\n--- Class Adapter (Inheritance-based) ---")


class XMLToJSONClassAdapter(LegacyXMLService):
    """
    Class Adapter: inherits from LegacyXMLService and adds
    JSON-compatible methods.

    Pros: Simpler code, direct access to parent methods.
    Cons: Tightly coupled to the specific parent class.
          Cannot adapt subclasses without more inheritance.
    """

    def get_json_data(self) -> dict:
        """Uses inherited get_xml_data(), converts to dict."""
        xml_data = self.get_xml_data()  # inherited method
        return simple_xml_to_dict(xml_data)


class_adapter = XMLToJSONClassAdapter()
print(f"Class Adapter result: {class_adapter.get_json_data()}")

print("""
Object Adapter vs Class Adapter:
  +------------------+------------------------------+
  | Object Adapter   | Class Adapter                |
  +------------------+------------------------------+
  | Uses composition | Uses inheritance             |
  | More flexible    | Simpler but less flexible    |
  | Can wrap any     | Tied to one specific class   |
  |   instance       |                              |
  | PREFERRED        | Use only when appropriate    |
  +------------------+------------------------------+
""")


# --- Example 2: Third-Party Weather API Adapter ---

print("--- Adapter: Third-Party Weather API ---")


# "Third-party" library — you CANNOT modify this
class ThirdPartyWeatherAPI:
    """Returns temperature in Fahrenheit and conditions in codes."""

    def get_temp_f(self, city: str) -> float:
        temps = {
            "New York": 68.0,
            "London": 55.4,
            "Tokyo": 77.0,
            "Istanbul": 82.4,
        }
        return temps.get(city, 72.0)

    def get_condition_code(self, city: str) -> int:
        """Returns condition as numeric code (legacy format)."""
        codes = {
            "New York": 2,    # partly cloudy
            "London": 3,      # rainy
            "Tokyo": 1,       # sunny
            "Istanbul": 1,    # sunny
        }
        return codes.get(city, 0)


# Our app expects Celsius and human-readable condition strings
class WeatherAdapter:
    """
    Adapter: converts Fahrenheit -> Celsius and
    numeric condition codes -> readable strings.
    """

    CONDITION_MAP = {
        0: "Unknown",
        1: "Sunny",
        2: "Partly Cloudy",
        3: "Rainy",
        4: "Snowy",
        5: "Stormy",
    }

    def __init__(self, api: ThirdPartyWeatherAPI):
        self._api = api

    def get_temperature_celsius(self, city: str) -> float:
        """Convert Fahrenheit to Celsius."""
        f = self._api.get_temp_f(city)
        return round((f - 32) * 5 / 9, 1)

    def get_condition(self, city: str) -> str:
        """Convert numeric code to human-readable string."""
        code = self._api.get_condition_code(city)
        return self.CONDITION_MAP.get(code, "Unknown")


weather = WeatherAdapter(ThirdPartyWeatherAPI())
for city in ["New York", "London", "Tokyo", "Istanbul"]:
    temp = weather.get_temperature_celsius(city)
    cond = weather.get_condition(city)
    print(f"  {city}: {temp} C, {cond}")


# ============================================================
# SECTION 2: DECORATOR PATTERN
# (This is the GoF Design Pattern, NOT Python's @decorator)
# ============================================================

print("\n" + "=" * 70)
print("SECTION 2: DECORATOR PATTERN")
print("(NOT the same as Python's @decorator syntax!)")
print("=" * 70)

# ---------------------------------------------------------------
# THE PROBLEM:
# ---------------------------------------------------------------
# You want to add behavior to individual objects at runtime,
# WITHOUT modifying their class or creating a huge number of
# subclasses.
#
# Without Decorator, you get a CLASS EXPLOSION:
#   - Coffee
#   - CoffeeWithMilk
#   - CoffeeWithSugar
#   - CoffeeWithMilkAndSugar
#   - CoffeeWithMilkAndSugarAndWhippedCream
#   - CoffeeWithWhippedCreamAndSugar  (different order?)
#   ...this grows EXPONENTIALLY with each new topping!
#
# ---------------------------------------------------------------
# REAL-WORLD ANALOGY: Coffee Shop
# ---------------------------------------------------------------
# At a coffee shop, you start with a BASE drink:
#   - Plain coffee: $2.00
#
# Then you add toppings/extras, each adding to the price:
#   - + Milk:          +$0.50  -> "Coffee + Milk"        = $2.50
#   - + Sugar:         +$0.25  -> "Coffee + Milk + Sugar" = $2.75
#   - + Whipped Cream: +$0.75  -> "... + Whipped Cream"   = $3.50
#
# Each topping WRAPS the existing drink. The barista does not
# make a completely new drink — they ADD layers on top.
# The drink's core does not change; extras are added around it.
#
# The Decorator pattern works the same way:
#   decorated = WhippedCream(Sugar(Milk(PlainCoffee())))
# Each decorator wraps the previous one, adding its behavior.
# ---------------------------------------------------------------

# ---------------------------------------------------------------
# IMPORTANT: Decorator Pattern vs Python @decorator syntax
# ---------------------------------------------------------------
# Python's @decorator is syntactic sugar for wrapping FUNCTIONS:
#
#   @my_decorator
#   def my_function():
#       pass
#   # equivalent to: my_function = my_decorator(my_function)
#
# The GoF Decorator Pattern wraps OBJECTS:
#
#   coffee = Milk(Sugar(PlainCoffee()))
#   # Each wrapper is an OBJECT that delegates to the inner one
#
# Key differences:
#   - Python @decorator: applied at DEFINITION time, wraps functions
#   - GoF Decorator:     applied at RUNTIME, wraps objects
#   - Python @decorator was INSPIRED by the GoF pattern, but they
#     are NOT the same thing.
# ---------------------------------------------------------------

print("\n--- Decorator: Coffee Shop Example ---")
print("Goal: add toppings dynamically without class explosion.\n")


# Step 1: Define the component interface
class Beverage(ABC):
    """Component interface: all beverages (base + decorated)."""

    @abstractmethod
    def description(self) -> str:
        """Return a human-readable description."""
        pass

    @abstractmethod
    def cost(self) -> float:
        """Return the total cost."""
        pass


# Step 2: Concrete components (base drinks)
class PlainCoffee(Beverage):
    """A simple, plain coffee with no extras."""

    def description(self) -> str:
        return "Plain Coffee"

    def cost(self) -> float:
        return 2.00


class GreenTea(Beverage):
    """A simple green tea."""

    def description(self) -> str:
        return "Green Tea"

    def cost(self) -> float:
        return 1.75


class Espresso(Beverage):
    """A shot of espresso."""

    def description(self) -> str:
        return "Espresso"

    def cost(self) -> float:
        return 2.50


# Step 3: Base decorator class
class BeverageDecorator(Beverage):
    """
    Base decorator: wraps a Beverage object.
    All concrete decorators inherit from this.
    Uses COMPOSITION: holds a reference to the wrapped beverage.
    """

    def __init__(self, beverage: Beverage):
        self._beverage = beverage

    @abstractmethod
    def description(self) -> str:
        pass

    @abstractmethod
    def cost(self) -> float:
        pass


# Step 4: Concrete decorators (toppings)
class MilkDecorator(BeverageDecorator):
    """Adds milk to any beverage."""

    def description(self) -> str:
        return self._beverage.description() + " + Milk"

    def cost(self) -> float:
        return self._beverage.cost() + 0.50


class SugarDecorator(BeverageDecorator):
    """Adds sugar to any beverage."""

    def description(self) -> str:
        return self._beverage.description() + " + Sugar"

    def cost(self) -> float:
        return self._beverage.cost() + 0.25


class WhippedCreamDecorator(BeverageDecorator):
    """Adds whipped cream to any beverage."""

    def description(self) -> str:
        return self._beverage.description() + " + Whipped Cream"

    def cost(self) -> float:
        return self._beverage.cost() + 0.75


class ChocolateDecorator(BeverageDecorator):
    """Adds chocolate syrup to any beverage."""

    def description(self) -> str:
        return self._beverage.description() + " + Chocolate"

    def cost(self) -> float:
        return self._beverage.cost() + 0.60


class VanillaDecorator(BeverageDecorator):
    """Adds vanilla flavor shot to any beverage."""

    def description(self) -> str:
        return self._beverage.description() + " + Vanilla"

    def cost(self) -> float:
        return self._beverage.cost() + 0.40


# Usage: build drinks by stacking decorators like layers
print("Building drinks with decorators:\n")

# Simple plain coffee
coffee = PlainCoffee()
print(f"  {coffee.description():45s} ${coffee.cost():.2f}")

# Coffee with milk
coffee_milk = MilkDecorator(coffee)
print(f"  {coffee_milk.description():45s} ${coffee_milk.cost():.2f}")

# Coffee with milk and sugar
coffee_milk_sugar = SugarDecorator(coffee_milk)
print(
    f"  {coffee_milk_sugar.description():45s} "
    f"${coffee_milk_sugar.cost():.2f}"
)

# Fully loaded: coffee + milk + sugar + whipped cream + chocolate
fully_loaded = ChocolateDecorator(
    WhippedCreamDecorator(
        SugarDecorator(
            MilkDecorator(PlainCoffee())
        )
    )
)
print(
    f"  {fully_loaded.description():45s} "
    f"${fully_loaded.cost():.2f}"
)

# Same decorators work on ANY beverage — green tea with extras!
fancy_tea = VanillaDecorator(SugarDecorator(GreenTea()))
print(f"  {fancy_tea.description():45s} ${fancy_tea.cost():.2f}")

# Double sugar espresso (same decorator applied TWICE)
double_sugar = SugarDecorator(SugarDecorator(Espresso()))
print(
    f"  {double_sugar.description():45s} "
    f"${double_sugar.cost():.2f}"
)

print("""
Why this avoids class explosion:
  - 3 base drinks x 5 toppings = 15+ subclasses WITHOUT Decorator
  - With Decorator: 3 base classes + 5 decorator classes = 8 total
  - And you can combine them in ANY order at runtime!
""")


# --- Example 2: Message Processing Pipeline (Decorator) ---

print("--- Decorator: Message Processing Pipeline ---")


class MessageProcessor(ABC):
    """Component interface for message processing."""

    @abstractmethod
    def process(self, message: str) -> str:
        pass


class BaseProcessor(MessageProcessor):
    """Concrete component: returns message as-is."""

    def process(self, message: str) -> str:
        return message


class UpperCaseDecorator(MessageProcessor):
    """Converts the processed message to uppercase."""

    def __init__(self, processor: MessageProcessor):
        self._processor = processor

    def process(self, message: str) -> str:
        result = self._processor.process(message)
        return result.upper()


class CensorDecorator(MessageProcessor):
    """Replaces banned words with asterisks."""

    def __init__(
        self,
        processor: MessageProcessor,
        banned_words: Optional[List[str]] = None
    ):
        self._processor = processor
        self._banned = banned_words or []

    def process(self, message: str) -> str:
        result = self._processor.process(message)
        for word in self._banned:
            result = result.replace(word, "*" * len(word))
        return result


class TimestampDecorator(MessageProcessor):
    """Prepends a timestamp to the processed message."""

    def __init__(self, processor: MessageProcessor):
        self._processor = processor

    def process(self, message: str) -> str:
        result = self._processor.process(message)
        return f"[2026-03-19 10:30] {result}"


class BracketDecorator(MessageProcessor):
    """Wraps the processed message in brackets."""

    def __init__(self, processor: MessageProcessor):
        self._processor = processor

    def process(self, message: str) -> str:
        result = self._processor.process(message)
        return f"[[ {result} ]]"


# Build a processing pipeline using decorators
pipeline = TimestampDecorator(
    BracketDecorator(
        UpperCaseDecorator(
            CensorDecorator(
                BaseProcessor(),
                banned_words=["bad", "ugly"]
            )
        )
    )
)

sample_msg = "This is a bad and ugly example message"
print(f"  Original:  {sample_msg}")
print(f"  Processed: {pipeline.process(sample_msg)}")


# ============================================================
# SECTION 3: FACADE PATTERN
# ============================================================

print("\n" + "=" * 70)
print("SECTION 3: FACADE PATTERN")
print("=" * 70)

# ---------------------------------------------------------------
# THE PROBLEM:
# ---------------------------------------------------------------
# A complex subsystem has many classes and interdependencies.
# Clients need to interact with multiple objects in a specific
# order. This makes the client code complicated and tightly
# coupled to the subsystem internals.
#
# You want a SIMPLE, UNIFIED interface to the complex subsystem.
#
# ---------------------------------------------------------------
# REAL-WORLD ANALOGY: Car Dashboard
# ---------------------------------------------------------------
# When you drive a car, you interact with a simple dashboard:
#   - Turn the key (or push Start button)
#   - Press the gas pedal
#   - Turn the steering wheel
#
# Behind the dashboard, DOZENS of complex systems work together:
#   - Battery sends power to the starter motor
#   - Starter motor cranks the engine
#   - Fuel pump delivers gasoline to the cylinders
#   - Spark plugs ignite the fuel-air mixture
#   - Transmission engages gears
#   - Alternator recharges the battery
#   - Cooling system prevents overheating
#
# YOU never deal with these subsystems directly. The dashboard
# is a FACADE — it hides all the complexity behind simple
# controls (key, pedals, wheel).
# ---------------------------------------------------------------

print("\n--- Facade: Home Theater System ---")
print("Problem: 5+ devices to configure for movie night.")
print("Solution: One HomeTheaterFacade with watch_movie().\n")


# --- Complex subsystem classes (each with its own interface) ---

class Television:
    """Subsystem: the TV screen."""

    def power_on(self) -> None:
        print("  [TV] Powering on...")

    def power_off(self) -> None:
        print("  [TV] Powering off...")

    def set_input(self, source: str) -> None:
        print(f"  [TV] Input set to: {source}")

    def set_brightness(self, level: int) -> None:
        print(f"  [TV] Brightness: {level}%")


class SoundSystem:
    """Subsystem: speakers and amplifier."""

    def power_on(self) -> None:
        print("  [Sound] Amplifier powering on...")

    def power_off(self) -> None:
        print("  [Sound] Amplifier powering off...")

    def set_volume(self, level: int) -> None:
        print(f"  [Sound] Volume: {level}")

    def enable_surround(self) -> None:
        print("  [Sound] Surround sound enabled")

    def set_mode(self, mode: str) -> None:
        print(f"  [Sound] Mode: {mode}")


class StreamingPlayer:
    """Subsystem: media player (Blu-ray, streaming box, etc.)."""

    def power_on(self) -> None:
        print("  [Player] Starting up...")

    def power_off(self) -> None:
        print("  [Player] Shutting down...")

    def play(self, title: str) -> None:
        print(f"  [Player] Now playing: '{title}'")

    def stop(self) -> None:
        print("  [Player] Playback stopped")

    def pause(self) -> None:
        print("  [Player] Playback paused")


class SmartLights:
    """Subsystem: room lighting."""

    def on(self, brightness: int = 100) -> None:
        print(f"  [Lights] On at {brightness}%")

    def off(self) -> None:
        print("  [Lights] Off")

    def dim(self, brightness: int = 20) -> None:
        print(f"  [Lights] Dimmed to {brightness}%")

    def set_color(self, color: str) -> None:
        print(f"  [Lights] Color: {color}")


class Projector:
    """Subsystem: projector screen."""

    def lower_screen(self) -> None:
        print("  [Projector] Screen lowered")

    def raise_screen(self) -> None:
        print("  [Projector] Screen raised")


# --- FACADE: wraps all subsystems into simple methods ---

class HomeTheaterFacade:
    """
    Facade: provides a simple interface to the complex home
    theater subsystem. The client calls watch_movie() and the
    facade orchestrates all 5 devices in the correct order.

    Key characteristics of Facade:
      1. Does NOT add new functionality — only simplifies access
      2. Subsystems are still directly accessible if needed
      3. One facade can wrap multiple subsystems
    """

    def __init__(self):
        self._tv = Television()
        self._sound = SoundSystem()
        self._player = StreamingPlayer()
        self._lights = SmartLights()
        self._projector = Projector()

    def watch_movie(self, movie: str) -> None:
        """One call to set up everything for movie night."""
        print(f"\n>> MOVIE MODE: '{movie}'")
        print("-" * 40)
        self._lights.dim(15)
        self._lights.set_color("warm white")
        self._projector.lower_screen()
        self._tv.power_on()
        self._tv.set_input("HDMI 1")
        self._tv.set_brightness(80)
        self._sound.power_on()
        self._sound.enable_surround()
        self._sound.set_volume(25)
        self._sound.set_mode("Cinema")
        self._player.power_on()
        self._player.play(movie)
        print(">> Enjoy the movie!\n")

    def end_movie(self) -> None:
        """One call to shut everything down."""
        print("\n>> SHUTTING DOWN")
        print("-" * 40)
        self._player.stop()
        self._player.power_off()
        self._sound.power_off()
        self._tv.power_off()
        self._projector.raise_screen()
        self._lights.on(100)
        print(">> System off. Lights restored.\n")

    def listen_music(self) -> None:
        """Music listening mode — no video needed."""
        print("\n>> MUSIC MODE")
        print("-" * 40)
        self._lights.dim(40)
        self._lights.set_color("blue")
        self._sound.power_on()
        self._sound.set_volume(18)
        self._sound.set_mode("Stereo")
        print(">> Ready for music.\n")


# Usage — look how simple the client code is!
theater = HomeTheaterFacade()
theater.watch_movie("Inception")
theater.end_movie()


# --- Example 2: File Processing Facade ---

print("--- Facade: File Processing Pipeline ---")


class FileReader:
    """Reads file content."""

    def read(self, path: str) -> str:
        return f"<content of '{path}'>"


class FileValidator:
    """Validates file content."""

    def validate(self, content: str) -> bool:
        return len(content) > 0


class FileTransformer:
    """Transforms file content."""

    def to_uppercase(self, content: str) -> str:
        return content.upper()


class FileWriter:
    """Writes content to a file."""

    def write(self, path: str, content: str) -> None:
        print(f"  [Writer] Saved to '{path}': {content}")


class FileProcessingFacade:
    """Facade: read -> validate -> transform -> write."""

    def __init__(self):
        self._reader = FileReader()
        self._validator = FileValidator()
        self._transformer = FileTransformer()
        self._writer = FileWriter()

    def process_and_save(self, source: str, dest: str) -> None:
        """Single method to handle the entire pipeline."""
        print(f"  Processing: {source} -> {dest}")
        content = self._reader.read(source)
        if self._validator.validate(content):
            transformed = self._transformer.to_uppercase(content)
            self._writer.write(dest, transformed)
        else:
            print("  ERROR: Validation failed!")


facade = FileProcessingFacade()
facade.process_and_save("report.txt", "report_processed.txt")


# ============================================================
# SECTION 4: PROXY PATTERN
# ============================================================

print("\n" + "=" * 70)
print("SECTION 4: PROXY PATTERN")
print("=" * 70)

# ---------------------------------------------------------------
# THE PROBLEM:
# ---------------------------------------------------------------
# You need to control access to an object. Reasons include:
#   - The object is expensive to create (lazy initialization)
#   - Access should be restricted based on permissions
#   - You want to log/audit every access to the object
#
# A Proxy stands between the client and the real object,
# intercepting requests and adding control logic.
#
# ---------------------------------------------------------------
# REAL-WORLD ANALOGY: Security Guard
# ---------------------------------------------------------------
# Imagine a building with a security guard at the entrance.
# You want to enter the building (the "real subject").
#
# The security guard (proxy) checks:
#   1. Do you have valid credentials? (Protection Proxy)
#   2. Signs you into the visitor log (Logging Proxy)
#   3. Only opens the door when someone actually arrives
#      — not preemptively (Virtual Proxy / Lazy Loading)
#
# The guard provides the SAME interface as the door (you walk
# through), but adds control, logging, and lazy behavior.
# ---------------------------------------------------------------
#
# THREE TYPES OF PROXY:
#
# 1. VIRTUAL PROXY (Lazy Loading):
#    Creates the expensive real object only when first needed.
#    Until then, the proxy stands in as a lightweight placeholder.
#
# 2. PROTECTION PROXY (Access Control):
#    Checks permissions/credentials before forwarding the
#    request to the real object.
#
# 3. LOGGING PROXY:
#    Records every operation performed on the real object
#    for auditing, debugging, or analytics.
# ---------------------------------------------------------------

# --- Virtual Proxy: Lazy Loading ---

print("\n--- Virtual Proxy: Lazy Loading Heavy Resource ---")
print("The real object is expensive to create (disk I/O, network).")
print("The proxy delays creation until first use.\n")


class HeavyImage:
    """
    Real Subject: a large image that takes time to load.
    Creating this object is EXPENSIVE (simulated with sleep).
    """

    def __init__(self, file_path: str):
        self._file_path = file_path
        self._load()  # expensive operation happens immediately!

    def _load(self) -> None:
        print(f"  [HEAVY] Loading '{self._file_path}' from disk...")
        time.sleep(0.1)  # simulate slow I/O
        self._data = f"<pixel data of {self._file_path}>"
        print(f"  [HEAVY] '{self._file_path}' loaded!")

    def display(self) -> None:
        print(f"  [IMAGE] Displaying {self._file_path}")

    def get_info(self) -> str:
        return f"Image: {self._file_path}"


class ImageProxy:
    """
    Virtual Proxy: delays HeavyImage creation until display()
    is actually called.

    On construction: NO loading happens. Very cheap.
    On first display(): creates HeavyImage (expensive, once).
    On subsequent display(): uses cached instance (fast).
    """

    def __init__(self, file_path: str):
        self._file_path = file_path
        self._real_image: Optional[HeavyImage] = None

    def display(self) -> None:
        if self._real_image is None:
            print("  [PROXY] First access - loading now...")
            self._real_image = HeavyImage(self._file_path)
        self._real_image.display()

    def get_info(self) -> str:
        if self._real_image is None:
            return f"Image (not yet loaded): {self._file_path}"
        return self._real_image.get_info()


print("Creating proxy (no loading yet)...")
proxy = ImageProxy("vacation_photo_4k.jpg")
print(f"Proxy info: {proxy.get_info()}")
print("\nFirst display() call - triggers loading:")
proxy.display()
print("\nSecond display() call - uses cache, NO reload:")
proxy.display()
print(f"Proxy info: {proxy.get_info()}")


# --- Protection Proxy: Access Control ---

print("\n--- Protection Proxy: Access-Controlled Document ---")


class Document:
    """Real Subject: a document with read and edit operations."""

    def __init__(self, title: str, content: str):
        self.title = title
        self.content = content

    def read(self) -> str:
        return f"[{self.title}]: {self.content}"

    def edit(self, new_content: str) -> None:
        self.content = new_content
        print(f"  Document '{self.title}' updated successfully.")


class User:
    """Represents a user with a name and role."""

    def __init__(self, name: str, role: str):
        self.name = name
        self.role = role  # "admin", "editor", "viewer"

    def __repr__(self) -> str:
        return f"User({self.name}, role={self.role})"


class DocumentProxy:
    """
    Protection Proxy: checks user permissions before allowing
    read or edit operations on the document.

    Rules:
      - Everyone can read.
      - Only 'admin' and 'editor' can edit.
    """

    def __init__(self, document: Document, user: User):
        self._document = document
        self._user = user

    def read(self) -> str:
        print(
            f"  [{self._user.name}] reading "
            f"(role: {self._user.role})"
        )
        return self._document.read()

    def edit(self, new_content: str) -> None:
        if self._user.role in ("admin", "editor"):
            print(
                f"  [{self._user.name}] EDIT ALLOWED "
                f"(role: {self._user.role})"
            )
            self._document.edit(new_content)
        else:
            print(
                f"  [{self._user.name}] ACCESS DENIED! "
                f"Role '{self._user.role}' cannot edit."
            )


doc = Document("Secret Report", "Confidential data here...")

admin_user = User("Alice", "admin")
viewer_user = User("Bob", "viewer")

# Admin access
admin_proxy = DocumentProxy(doc, admin_user)
print(admin_proxy.read())
admin_proxy.edit("Updated confidential data")

print()

# Viewer access
viewer_proxy = DocumentProxy(doc, viewer_user)
print(viewer_proxy.read())
viewer_proxy.edit("Hacking attempt!")  # DENIED


# --- Logging Proxy ---

print("\n--- Logging Proxy: Database Query Logger ---")


class DatabaseService:
    """Real Subject: executes database queries."""

    def query(self, sql: str) -> str:
        return f"Result for [{sql}]"

    def execute(self, sql: str) -> None:
        print(f"  [DB] Executed: {sql}")


class LoggingDatabaseProxy:
    """
    Logging Proxy: wraps DatabaseService and records every
    query for auditing purposes.
    """

    def __init__(self, service: DatabaseService):
        self._service = service
        self._log: List[Dict[str, str]] = []

    def query(self, sql: str) -> str:
        self._log.append({
            "type": "query",
            "sql": sql,
            "time": "2026-03-19 14:30:00",
        })
        print(f"  [LOG] Query: {sql}")
        result = self._service.query(sql)
        print("  [LOG] Result received")
        return result

    def execute(self, sql: str) -> None:
        self._log.append({
            "type": "execute",
            "sql": sql,
            "time": "2026-03-19 14:30:05",
        })
        print(f"  [LOG] Execute: {sql}")
        self._service.execute(sql)

    def show_log(self) -> None:
        """Display all recorded operations."""
        print(f"\n  Audit Log ({len(self._log)} operations):")
        for i, entry in enumerate(self._log, 1):
            print(
                f"    {i}. [{entry['type'].upper()}] "
                f"{entry['sql']}"
            )


db = LoggingDatabaseProxy(DatabaseService())
db.query("SELECT * FROM users")
db.query("SELECT * FROM orders WHERE status='active'")
db.execute("UPDATE users SET last_login=NOW() WHERE id=42")
db.show_log()


# ============================================================
# SECTION 5: COMPOSITE PATTERN
# ============================================================

print("\n" + "=" * 70)
print("SECTION 5: COMPOSITE PATTERN")
print("=" * 70)

# ---------------------------------------------------------------
# THE PROBLEM:
# ---------------------------------------------------------------
# You need to represent a tree (hierarchical) structure where
# individual objects and groups of objects should be treated
# UNIFORMLY through the same interface.
#
# ---------------------------------------------------------------
# REAL-WORLD ANALOGY: File System
# ---------------------------------------------------------------
# On your computer:
#   - A FILE is a single item (leaf node). It has a name and size.
#   - A FOLDER (directory) CONTAINS files or other folders.
#     Its "size" is the SUM of everything inside it.
#
# Both files and folders live in the same tree structure.
# You can ask either one for its name or size — the interface
# is the same. But a folder recursively calculates its size
# from its children.
#
#   project/
#   |-- src/
#   |   |-- main.py        (2 KB)
#   |   |-- utils.py        (1 KB)
#   |   |-- models/
#   |       |-- user.py     (1.5 KB)
#   |-- tests/
#   |   |-- test_main.py   (3 KB)
#   |-- README.md           (4 KB)
#
#   Size of "src/models/" = 1.5 KB
#   Size of "src/"         = 2 + 1 + 1.5 = 4.5 KB
#   Size of "project/"     = 4.5 + 3 + 4 = 11.5 KB
# ---------------------------------------------------------------

print("\n--- Composite: File System ---")
print("Files (leaf) and Directories (composite) share an interface.\n")


# Step 1: Component — the common interface
class FileSystemComponent(ABC):
    """
    Component: the interface shared by both File (leaf)
    and Directory (composite).
    """

    def __init__(self, name: str):
        self._name = name

    @property
    def name(self) -> str:
        return self._name

    @abstractmethod
    def get_size(self) -> int:
        """Return size in bytes."""
        pass

    @abstractmethod
    def display(self, indent: int = 0) -> None:
        """Display the tree structure."""
        pass


# Step 2: Leaf — individual file, no children
class File(FileSystemComponent):
    """
    Leaf: a single file with a fixed size.
    Cannot contain other components.
    """

    def __init__(self, name: str, size_bytes: int):
        super().__init__(name)
        self._size = size_bytes

    def get_size(self) -> int:
        return self._size

    def display(self, indent: int = 0) -> None:
        space = "  " * indent
        size_kb = self._size / 1024
        print(f"{space}  {self._name} ({size_kb:.1f} KB)")


# Step 3: Composite — directory that holds children
class Directory(FileSystemComponent):
    """
    Composite: a directory that can contain Files and other
    Directories. Its size is the SUM of all children's sizes.
    """

    def __init__(self, name: str):
        super().__init__(name)
        self._children: List[FileSystemComponent] = []

    def add(self, component: FileSystemComponent) -> None:
        """Add a file or directory to this directory."""
        self._children.append(component)

    def remove(self, component: FileSystemComponent) -> None:
        """Remove a file or directory from this directory."""
        self._children.remove(component)

    def get_size(self) -> int:
        """Recursively sum the sizes of all children."""
        return sum(child.get_size() for child in self._children)

    def display(self, indent: int = 0) -> None:
        """Recursively display the tree structure."""
        space = "  " * indent
        size_kb = self.get_size() / 1024
        print(f"{space}[{self._name}/] ({size_kb:.1f} KB)")
        for child in self._children:
            child.display(indent + 1)

    def file_count(self) -> int:
        """Recursively count all files (not directories)."""
        total = 0
        for child in self._children:
            if isinstance(child, File):
                total += 1
            elif isinstance(child, Directory):
                total += child.file_count()
        return total

    def find_by_name(self, name: str) -> List[FileSystemComponent]:
        """Recursively search for components matching a name."""
        results: List[FileSystemComponent] = []
        for child in self._children:
            if child.name == name:
                results.append(child)
            if isinstance(child, Directory):
                results.extend(child.find_by_name(name))
        return results


# Build a file system tree
root = Directory("project")

# src directory
src = Directory("src")
src.add(File("main.py", 2048))
src.add(File("utils.py", 1024))
src.add(File("config.py", 512))

# src/models subdirectory
models = Directory("models")
models.add(File("user.py", 1536))
models.add(File("order.py", 2560))
src.add(models)

# tests directory
tests = Directory("tests")
tests.add(File("test_main.py", 3072))
tests.add(File("test_utils.py", 1024))

# docs directory
docs = Directory("docs")
docs.add(File("README.md", 4096))
docs.add(File("API.md", 2048))

# Assemble root
root.add(src)
root.add(tests)
root.add(docs)
root.add(File(".gitignore", 256))
root.add(File("requirements.txt", 128))

# Display the entire tree
print("File System Tree:")
root.display()
print(f"\nTotal size:  {root.get_size() / 1024:.1f} KB")
print(f"Total files: {root.file_count()}")

# Search functionality
print("\nSearching for 'test_main.py':")
found = root.find_by_name("test_main.py")
for item in found:
    print(f"  Found: {item.name} ({item.get_size()} bytes)")


# --- Example 2: Organization Chart (Composite) ---

print("\n--- Composite: Organization Chart ---")


class OrgComponent(ABC):
    """Component for organization hierarchy."""

    def __init__(self, name: str, title: str):
        self._name = name
        self._title = title

    @property
    def name(self) -> str:
        return self._name

    @abstractmethod
    def display(self, indent: int = 0) -> None:
        pass

    @abstractmethod
    def headcount(self) -> int:
        pass


class Employee(OrgComponent):
    """Leaf: an individual employee with no direct reports."""

    def display(self, indent: int = 0) -> None:
        space = "  " * indent
        print(f"{space}  {self._name} ({self._title})")

    def headcount(self) -> int:
        return 1


class Department(OrgComponent):
    """Composite: a department containing employees or sub-depts."""

    def __init__(self, name: str, title: str = "Department"):
        super().__init__(name, title)
        self._members: List[OrgComponent] = []

    def add(self, member: OrgComponent) -> None:
        self._members.append(member)

    def display(self, indent: int = 0) -> None:
        space = "  " * indent
        count = self.headcount()
        print(f"{space}[{self._name}] ({count} people)")
        for member in self._members:
            member.display(indent + 1)

    def headcount(self) -> int:
        return sum(m.headcount() for m in self._members)


# Build organization
company = Department("TechCorp")

engineering = Department("Engineering")
engineering.add(Employee("Alice", "Senior Developer"))
engineering.add(Employee("Bob", "Junior Developer"))
engineering.add(Employee("Charlie", "DevOps Engineer"))

backend_team = Department("Backend Team")
backend_team.add(Employee("Diana", "Backend Developer"))
backend_team.add(Employee("Eve", "Backend Developer"))
engineering.add(backend_team)

marketing = Department("Marketing")
marketing.add(Employee("Frank", "Marketing Director"))
marketing.add(Employee("Grace", "SEO Specialist"))

company.add(engineering)
company.add(marketing)
company.add(Employee("Henry", "CEO"))

print("\nOrganization Chart:")
company.display()
print(f"\nTotal headcount: {company.headcount()}")


# ============================================================
# SECTION 6: BRIDGE PATTERN (Brief)
# ============================================================

print("\n" + "=" * 70)
print("SECTION 6: BRIDGE PATTERN (Brief)")
print("=" * 70)

# ---------------------------------------------------------------
# THE PROBLEM:
# ---------------------------------------------------------------
# You have two dimensions of variation that can grow independently:
#   - Abstraction (WHAT you draw): Circle, Square, Triangle
#   - Implementation (HOW you draw): Vector, Raster, SVG
#
# Without Bridge, you get a Cartesian product of classes:
#   VectorCircle, VectorSquare, VectorTriangle,
#   RasterCircle, RasterSquare, RasterTriangle,
#   SVGCircle, SVGSquare, SVGTriangle  ...  (9 classes!)
#
# Adding a new shape OR a new renderer requires N new classes.
#
# SOLUTION: separate abstraction and implementation into two
# independent hierarchies connected by a "bridge" (composition).
#
#   Shapes (abstraction):  Circle, Square    (2 classes)
#   Renderers (impl):      Vector, Raster   (2 classes)
#   Total: 4 classes instead of 4 (2 x 2) separate combos.
# ---------------------------------------------------------------

print("\n--- Bridge: Shape x Renderer ---")
print("Separating WHAT (shape) from HOW (rendering).\n")


# Implementation hierarchy: HOW to render
class Renderer(ABC):
    """Implementation interface: how shapes are drawn."""

    @abstractmethod
    def render_circle(self, radius: float) -> None:
        pass

    @abstractmethod
    def render_square(self, side: float) -> None:
        pass


class VectorRenderer(Renderer):
    """Draws shapes as vector graphics (lines and curves)."""

    def render_circle(self, radius: float) -> None:
        print(
            f"  [Vector] Drawing circle with "
            f"radius {radius} as vector paths"
        )

    def render_square(self, side: float) -> None:
        print(
            f"  [Vector] Drawing square with "
            f"side {side} as vector lines"
        )


class RasterRenderer(Renderer):
    """Draws shapes as raster graphics (pixels)."""

    def render_circle(self, radius: float) -> None:
        print(
            f"  [Raster] Drawing circle with "
            f"radius {radius} as pixels"
        )

    def render_square(self, side: float) -> None:
        print(
            f"  [Raster] Drawing square with "
            f"side {side} as pixels"
        )


# Abstraction hierarchy: WHAT to draw
class Shape(ABC):
    """
    Abstraction: defines shape interface.
    Holds a reference to a Renderer (the BRIDGE).
    """

    def __init__(self, renderer: Renderer):
        self._renderer = renderer  # <-- the bridge

    @abstractmethod
    def draw(self) -> None:
        pass

    @abstractmethod
    def resize(self, factor: float) -> None:
        pass


class Circle(Shape):
    """A circle shape that delegates rendering to a Renderer."""

    def __init__(self, renderer: Renderer, radius: float):
        super().__init__(renderer)
        self._radius = radius

    def draw(self) -> None:
        self._renderer.render_circle(self._radius)

    def resize(self, factor: float) -> None:
        self._radius *= factor
        print(f"  Circle resized to radius {self._radius}")


class Square(Shape):
    """A square shape that delegates rendering to a Renderer."""

    def __init__(self, renderer: Renderer, side: float):
        super().__init__(renderer)
        self._side = side

    def draw(self) -> None:
        self._renderer.render_square(self._side)

    def resize(self, factor: float) -> None:
        self._side *= factor
        print(f"  Square resized to side {self._side}")


# Usage: mix and match shapes with renderers at runtime
vector = VectorRenderer()
raster = RasterRenderer()

# Same circle, different renderers
circle_v = Circle(vector, 5.0)
circle_r = Circle(raster, 5.0)

print("Same circle, different renderers:")
circle_v.draw()
circle_r.draw()

# Same renderer, different shapes
print("\nSame renderer (vector), different shapes:")
square_v = Square(vector, 10.0)
circle_v.draw()
square_v.draw()

# Resize and redraw
print("\nResize and redraw:")
circle_v.resize(2.0)
circle_v.draw()

print("""
Bridge Pattern Summary:
  - Separates ABSTRACTION (what) from IMPLEMENTATION (how)
  - Both hierarchies can grow independently
  - Adding a new shape: 1 new class (not N per renderer)
  - Adding a new renderer: 1 new class (not N per shape)
  - Connected through composition (the 'bridge')
""")


# ============================================================
# COMPARISON TABLE: All Structural Patterns
# ============================================================

print("=" * 70)
print("COMPARISON: ALL STRUCTURAL PATTERNS")
print("=" * 70)

comparison = """
+------------+-------------------------------------+-------------------+
| Pattern    | What It Does                        | Key Concept       |
+------------+-------------------------------------+-------------------+
| Adapter    | Makes incompatible interfaces work  | Translation       |
|            | together without modifying them      |                   |
+------------+-------------------------------------+-------------------+
| Decorator  | Adds behavior to objects dynamically | Wrapping/Layering |
|            | without subclassing                  |                   |
+------------+-------------------------------------+-------------------+
| Facade     | Provides simple interface to a       | Simplification    |
|            | complex subsystem                    |                   |
+------------+-------------------------------------+-------------------+
| Proxy      | Controls access to an object         | Interception      |
|            | (lazy load, permissions, logging)    |                   |
+------------+-------------------------------------+-------------------+
| Composite  | Treats individual objects and groups | Tree / Recursion  |
|            | uniformly in a tree structure        |                   |
+------------+-------------------------------------+-------------------+
| Bridge     | Separates abstraction from           | Decoupling        |
|            | implementation independently         |                   |
+------------+-------------------------------------+-------------------+
"""
print(comparison)


# ============================================================
# EXERCISES
# ============================================================

print("=" * 70)
print("EXERCISES")
print("=" * 70)

print("""
EXERCISE 1: Adapter - Currency Converter
-----------------------------------------
You have a third-party payment system that returns amounts in
US Dollars (USD). Your application displays everything in Euros.

  class USPaymentGateway:
      def charge_usd(self, amount: float) -> str:
          return f"Charged ${amount:.2f} USD"
      def get_balance_usd(self) -> float:
          return 1250.00

Tasks:
  - Create a EuroPaymentAdapter that wraps USPaymentGateway
  - adapter.charge_eur(amount) should convert EUR -> USD and call
    the gateway (use rate: 1 EUR = 1.08 USD)
  - adapter.get_balance_eur() should return balance in EUR
  - Test with charging 50 EUR and displaying the balance


EXERCISE 2: Decorator - Pizza Order System
--------------------------------------------
Build a pizza ordering system using the Decorator pattern.

Base pizzas:
  - MargheritaPizza: $8.00, description "Margherita"
  - PepperoniPizza:  $10.00, description "Pepperoni"

Topping decorators (each adds cost and updates description):
  - ExtraCheese:  +$1.50
  - Mushrooms:    +$1.00
  - Olives:       +$0.75
  - Jalapenos:    +$0.50

Tasks:
  - Implement the base Pizza interface with description() and cost()
  - Create PizzaToppingDecorator base class
  - Create all 4 topping decorators
  - Build: Margherita + ExtraCheese + Mushrooms + Jalapenos
  - Print the full description and total cost
  - Show that the same decorators work on PepperoniPizza too


EXERCISE 3: Facade - Computer Boot Sequence
---------------------------------------------
Subsystem classes: CPU, RAM, SSD, Display, Keyboard
Each has start() and stop() methods that print their status.

Tasks:
  - Create a ComputerFacade class
  - boot() method starts all subsystems in correct order:
    CPU -> RAM -> SSD -> Display -> Keyboard
  - shutdown() method stops them in reverse order
  - User only calls computer.boot() and computer.shutdown()
  - Add a restart() method that calls shutdown() then boot()


EXERCISE 4: Proxy - Caching Proxy for Weather Service
------------------------------------------------------
A WeatherService has a fetch_weather(city) method that is slow
(simulates an API call with time.sleep(0.5)).

Tasks:
  - Create a CachingWeatherProxy
  - First call for a city: fetch from real service, cache result
  - Subsequent calls for same city: return from cache instantly
  - Add a clear_cache() method
  - Test: call fetch_weather("London") 3 times
    -> Only the first call should be slow
  - Add cache_stats() that shows hit/miss counts


EXERCISE 5: Composite - Shopping Cart
---------------------------------------
Leaf: Product(name, price) with a total_price() method
Composite: ProductBundle(name) that contains Products or other
  ProductBundles, with total_price() returning the sum

Tasks:
  - Create Product and ProductBundle classes sharing an interface
  - Build a cart with:
    * Individual items: "Book" ($15), "Pen" ($3)
    * Bundle "Electronics Kit": "Mouse" ($25) + "Keyboard" ($45)
    * Bundle "Office Pack": "Notebook" ($5) + "Stapler" ($8)
  - Add all to a root "Shopping Cart" composite
  - Print the tree structure with prices
  - Print the grand total
  - Add an item_count() method that counts all leaf products
""")


# ============================================================
# MODULE SUMMARY
# ============================================================

print("=" * 70)
print("MODULE SUMMARY")
print("=" * 70)

print("""
Structural Design Patterns help you compose classes and objects
into larger, flexible structures WITHOUT modifying existing code.

  Adapter:    Makes incompatible interfaces work together.
              -> "I have a US plug, I need a European socket."

  Decorator:  Adds behavior to objects dynamically by wrapping.
              -> "Plain coffee + milk + sugar + whipped cream."
              -> NOT the same as Python's @decorator syntax!

  Facade:     Simplifies a complex subsystem with one interface.
              -> "Turn key to start car (hides engine complexity)."

  Proxy:      Controls access to an object.
              -> "Security guard checks your badge before entry."
              -> Virtual (lazy load), Protection (access control),
                 Logging (audit trail).

  Composite:  Treats individual items and groups uniformly.
              -> "Files and folders in a file system."
              -> Tree structure with recursive operations.

  Bridge:     Separates what from how (abstraction from impl).
              -> "Circle/Square x Vector/Raster — mix and match."

COMMON THEME across all structural patterns:
  -> Add functionality WITHOUT changing existing code.
  -> Fully aligned with the Open/Closed Principle (SOLID).
  -> Use COMPOSITION to build flexible structures.

Next up: Behavioral Design Patterns (Observer, Strategy, etc.)
""")
