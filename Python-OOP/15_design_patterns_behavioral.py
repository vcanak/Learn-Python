"""
=============================================================
  TOPIC 15 — BEHAVIORAL DESIGN PATTERNS
=============================================================
Covers:
  1. Observer    -- one object changes, many others react
  2. Strategy    -- swap algorithms at runtime
  3. Command     -- encapsulate a request as an object
  4. State       -- behavior changes based on internal state
  5. Iterator    -- traverse a collection without exposing internals
  6. Template Method -- define skeleton, subclasses fill steps
  7. Chain of Responsibility -- pass request along a chain

Behavioral patterns are all about COMMUNICATION between objects.
They define HOW objects interact and distribute responsibility.

Structural patterns (Topic 14) care about object COMPOSITION.
Behavioral patterns care about object COLLABORATION.

Think of it this way:
  - Creational  = "How do we BUILD objects?"
  - Structural  = "How do we COMBINE objects?"
  - Behavioral  = "How do objects TALK to each other?"
"""

from abc import ABC, abstractmethod
import json
import csv
import io
import time  # noqa: F401
from typing import List, Dict, Any, Optional, Callable  # noqa: F401


# =============================================================
# 1 - OBSERVER PATTERN
# =============================================================
# PROBLEM:
#   You have one object whose state changes (the "subject").
#   When it changes, many OTHER objects need to be notified
#   and updated automatically. But you do NOT want tight coupling
#   — the subject should not need to know details about observers.
#
# REAL-WORLD ANALOGY — YouTube Subscriptions:
#   - A YouTube channel is the SUBJECT (also called "publisher").
#   - You and thousands of others are OBSERVERS (subscribers).
#   - When the channel uploads a video, ALL subscribers get
#     a notification. The channel doesn't personally call each
#     subscriber — it just "emits" a notification and the
#     platform delivers it to everyone on the list.
#   - You can SUBSCRIBE (start getting notifications) or
#     UNSUBSCRIBE (stop getting notifications) at any time.
#   - The channel doesn't care WHO is subscribed — it just
#     publishes. This is DECOUPLING.
#
# HOW IT WORKS:
#   1. Subject keeps a list of observers.
#   2. Observers register themselves with the subject.
#   3. When subject's state changes, it calls a method on
#      each observer (usually called "update" or "notify").
#   4. Observers can unregister at any time.
#
# WHEN TO USE:
#   - Event systems (click handlers, keyboard events)
#   - UI updates (data model changes -> view refreshes)
#   - Logging (multiple loggers listen to events)
#   - Notification systems (email, SMS, push)
#   - Chat applications (new message -> all clients update)

# --- Example 1: Generic EventEmitter base class ---

class EventEmitter:
    """A reusable base class that any object can inherit to
    gain event-publishing abilities. Inspired by Node.js
    EventEmitter and browser addEventListener.

    Usage:
        emitter = EventEmitter()
        emitter.on("click", my_handler)   # subscribe
        emitter.emit("click", data)       # publish
        emitter.off("click", my_handler)  # unsubscribe
    """

    def __init__(self):
        # Dict mapping event names to lists of callback functions.
        # Example: {"click": [handler1, handler2], "load": [handler3]}
        self._listeners: Dict[str, List[Callable]] = {}

    def on(self, event: str, callback: Callable) -> None:
        """Subscribe a callback to an event.

        Args:
            event: The event name (e.g., "data_changed").
            callback: Function to call when event fires.
        """
        if event not in self._listeners:
            self._listeners[event] = []
        if callback not in self._listeners[event]:
            self._listeners[event].append(callback)

    def off(self, event: str, callback: Callable) -> None:
        """Unsubscribe a callback from an event.

        Args:
            event: The event name.
            callback: The function to remove.
        """
        if event in self._listeners:
            self._listeners[event] = [
                cb for cb in self._listeners[event]
                if cb != callback
            ]

    def emit(self, event: str, *args, **kwargs) -> None:
        """Fire an event, calling all registered callbacks.

        Args:
            event: The event name to fire.
            *args, **kwargs: Data passed to each callback.
        """
        if event in self._listeners:
            for callback in self._listeners[event]:
                callback(*args, **kwargs)

    def listener_count(self, event: str) -> int:
        """Return how many listeners are registered for an event."""
        return len(self._listeners.get(event, []))


# Let's test the generic EventEmitter:
print("=" * 60)
print("OBSERVER PATTERN")
print("=" * 60)

emitter = EventEmitter()


def on_greet(name):
    print(f"  Hello, {name}!")


def on_greet_formal(name):
    print(f"  Good day, {name}. How do you do?")


emitter.on("greet", on_greet)
emitter.on("greet", on_greet_formal)

print("\nEmitting 'greet' event with 'Alice':")
emitter.emit("greet", "Alice")

# Unsubscribe one listener:
emitter.off("greet", on_greet_formal)
print("\nAfter removing formal greeter:")
emitter.emit("greet", "Bob")


# --- Example 2: WeatherStation (classic Observer) ---

class WeatherStation(EventEmitter):
    """A weather station that publishes temperature, humidity,
    and pressure data. When new readings come in, all
    subscribed displays get notified automatically.

    This is the SUBJECT (publisher).
    """

    def __init__(self):
        super().__init__()
        self._temperature: float = 0.0
        self._humidity: float = 0.0
        self._pressure: float = 0.0

    def set_measurements(
        self, temperature: float, humidity: float, pressure: float
    ) -> None:
        """Update weather data and notify all observers."""
        self._temperature = temperature
        self._humidity = humidity
        self._pressure = pressure
        # Emit event with the new data as a dictionary.
        self.emit("weather_update", {
            "temperature": self._temperature,
            "humidity": self._humidity,
            "pressure": self._pressure,
        })


class PhoneDisplay:
    """Observer: displays weather on a phone screen."""

    def update(self, data: dict) -> None:
        print(
            f"  [Phone] {data['temperature']}°C, "
            f"{data['humidity']}% humidity"
        )


class TVDisplay:
    """Observer: displays weather on a TV screen."""

    def update(self, data: dict) -> None:
        print(
            f"  [TV] Temperature: {data['temperature']}°C | "
            f"Pressure: {data['pressure']} hPa"
        )


class WebDashboard:
    """Observer: displays weather on a web dashboard."""

    def update(self, data: dict) -> None:
        print(
            f"  [Web] Temp={data['temperature']}°C "
            f"Hum={data['humidity']}% "
            f"Pres={data['pressure']}hPa"
        )


# Wire everything up:
station = WeatherStation()
phone = PhoneDisplay()
tv = TVDisplay()
web = WebDashboard()

# Subscribe displays to the weather station:
station.on("weather_update", phone.update)
station.on("weather_update", tv.update)
station.on("weather_update", web.update)

print("\n--- Weather Station Example ---")
print("New readings: 25°C, 60%, 1013 hPa")
station.set_measurements(25.0, 60.0, 1013.0)

print("\nRemoving TV display, new readings: 30°C, 45%, 1010 hPa")
station.off("weather_update", tv.update)
station.set_measurements(30.0, 45.0, 1010.0)

# KEY INSIGHT: The WeatherStation does NOT import or know about
# PhoneDisplay, TVDisplay, or WebDashboard. It just emits events.
# Any object with an "update" method can subscribe. This is
# DECOUPLING — the publisher is independent of its subscribers.


# --- Example 3: Simple stock price watcher ---

class StockTicker(EventEmitter):
    """Publishes stock price changes."""

    def __init__(self):
        super().__init__()
        self._prices: Dict[str, float] = {}

    def update_price(self, symbol: str, price: float) -> None:
        old_price = self._prices.get(symbol, price)
        self._prices[symbol] = price
        self.emit("price_change", {
            "symbol": symbol,
            "old_price": old_price,
            "new_price": price,
            "change": price - old_price,
        })


def alert_big_changes(data: dict) -> None:
    if abs(data["change"]) > 5:
        direction = "UP" if data["change"] > 0 else "DOWN"
        print(
            f"  ALERT: {data['symbol']} went {direction} "
            f"by ${abs(data['change']):.2f}!"
        )


def log_all_changes(data: dict) -> None:
    print(
        f"  LOG: {data['symbol']} "
        f"${data['old_price']:.2f} -> ${data['new_price']:.2f}"
    )


ticker = StockTicker()
ticker.on("price_change", alert_big_changes)
ticker.on("price_change", log_all_changes)

print("\n--- Stock Ticker Example ---")
ticker.update_price("AAPL", 150.00)
ticker.update_price("AAPL", 158.50)  # Big change!
ticker.update_price("GOOG", 2800.00)
ticker.update_price("GOOG", 2790.00)  # Small change, no alert


# =============================================================
# 2 - STRATEGY PATTERN
# =============================================================
# PROBLEM:
#   You have multiple algorithms that do the same job differently.
#   You want to pick which one to use AT RUNTIME, without
#   modifying the class that uses it.
#
# REAL-WORLD ANALOGY — GPS Navigation:
#   - You tell your GPS: "Take me to the airport."
#   - The GPS can use DIFFERENT ROUTE ALGORITHMS:
#       * Fastest route (highways, may cost tolls)
#       * Shortest route (fewer kilometers, may be slow)
#       * Avoid tolls (longer but free)
#       * Scenic route (pretty but slow)
#   - The DESTINATION is the same. The ALGORITHM differs.
#   - You can SWITCH strategy at any time: "Actually, avoid
#     tolls." The GPS doesn't need to be rewritten — it just
#     swaps the routing algorithm.
#
# WITHOUT STRATEGY (bad — if/elif mess):
#   def navigate(mode):
#       if mode == "fastest": ...
#       elif mode == "shortest": ...
#       elif mode == "no_tolls": ...
#       # Adding a new mode means modifying this function!
#
# WITH STRATEGY (good — each algorithm is its own class):
#   Each algorithm is a separate class. The navigator holds
#   a reference to whichever strategy is active.
#
# WHEN TO USE:
#   - Multiple algorithms for the same task
#   - You need to switch algorithms at runtime
#   - You want to avoid giant if/elif chains
#   - Different behaviors for different user preferences

print("\n" + "=" * 60)
print("STRATEGY PATTERN")
print("=" * 60)


# --- Example 1: Payment Processing ---

class PaymentStrategy(ABC):
    """Abstract base class for all payment strategies."""

    @abstractmethod
    def pay(self, amount: float) -> str:
        """Process a payment. Returns a confirmation message."""
        pass


class CreditCardPayment(PaymentStrategy):
    """Strategy: pay by credit card."""

    def __init__(self, card_number: str, name: str):
        self._card_number = card_number
        self._name = name

    def pay(self, amount: float) -> str:
        masked = "****-" + self._card_number[-4:]
        return (
            f"Paid ${amount:.2f} with credit card {masked} "
            f"({self._name})"
        )


class PayPalPayment(PaymentStrategy):
    """Strategy: pay via PayPal."""

    def __init__(self, email: str):
        self._email = email

    def pay(self, amount: float) -> str:
        return f"Paid ${amount:.2f} via PayPal ({self._email})"


class BitcoinPayment(PaymentStrategy):
    """Strategy: pay with Bitcoin."""

    def __init__(self, wallet_address: str):
        self._wallet = wallet_address

    def pay(self, amount: float) -> str:
        short_wallet = self._wallet[:8] + "..."
        return (
            f"Paid ${amount:.2f} in Bitcoin to wallet "
            f"{short_wallet}"
        )


class ShoppingCart:
    """Uses a payment STRATEGY to process checkout.
    The cart doesn't care HOW the payment is made — it just
    delegates to whatever strategy is set.
    """

    def __init__(self):
        self._items: List[tuple] = []
        self._payment_strategy: Optional[PaymentStrategy] = None

    def add_item(self, name: str, price: float) -> None:
        self._items.append((name, price))

    def set_payment_strategy(self, strategy: PaymentStrategy):
        """Switch payment method at any time."""
        self._payment_strategy = strategy

    def get_total(self) -> float:
        return sum(price for _, price in self._items)

    def checkout(self) -> str:
        if not self._payment_strategy:
            return "ERROR: No payment method selected!"
        if not self._items:
            return "ERROR: Cart is empty!"
        total = self.get_total()
        result = self._payment_strategy.pay(total)
        self._items.clear()
        return result


cart = ShoppingCart()
cart.add_item("Python Book", 39.99)
cart.add_item("Mechanical Keyboard", 89.99)

print("\n--- Payment Strategy Example ---")

# Pay with credit card:
cart.set_payment_strategy(
    CreditCardPayment("1234-5678-9012-3456", "Alice")
)
print(cart.checkout())

# Add more items and pay with PayPal:
cart.add_item("USB Hub", 24.99)
cart.set_payment_strategy(PayPalPayment("alice@email.com"))
print(cart.checkout())

# Pay with Bitcoin:
cart.add_item("Monitor", 299.99)
cart.set_payment_strategy(BitcoinPayment("1A2b3C4d5E6f7G8h"))
print(cart.checkout())


# --- Example 2: Sorting with different comparison strategies ---

class SortStrategy(ABC):
    """Abstract sorting strategy."""

    @abstractmethod
    def sort(self, data: list) -> list:
        pass


class AscendingSort(SortStrategy):
    def sort(self, data: list) -> list:
        return sorted(data)


class DescendingSort(SortStrategy):
    def sort(self, data: list) -> list:
        return sorted(data, reverse=True)


class AbsoluteValueSort(SortStrategy):
    """Sort by absolute value — useful for magnitudes."""
    def sort(self, data: list) -> list:
        return sorted(data, key=abs)


class DataProcessor:
    """Processes data using a pluggable sort strategy."""

    def __init__(self, strategy: SortStrategy):
        self._strategy = strategy

    def set_strategy(self, strategy: SortStrategy):
        self._strategy = strategy

    def process(self, data: list) -> list:
        return self._strategy.sort(data)


numbers = [3, -1, 4, -1, 5, -9, 2, -6]
processor = DataProcessor(AscendingSort())

print("\n--- Sorting Strategy Example ---")
print(f"Original:   {numbers}")
print(f"Ascending:  {processor.process(numbers)}")

processor.set_strategy(DescendingSort())
print(f"Descending: {processor.process(numbers)}")

processor.set_strategy(AbsoluteValueSort())
print(f"By |value|: {processor.process(numbers)}")


# --- Example 3: Text formatting strategies ---

class TextFormatter(ABC):
    @abstractmethod
    def format(self, text: str) -> str:
        pass


class UpperCaseFormatter(TextFormatter):
    def format(self, text: str) -> str:
        return text.upper()


class TitleCaseFormatter(TextFormatter):
    def format(self, text: str) -> str:
        return text.title()


class SlugFormatter(TextFormatter):
    """Convert to URL-friendly slug: "Hello World" -> "hello-world" """
    def format(self, text: str) -> str:
        return text.lower().replace(" ", "-")


def display_text(text: str, formatter: TextFormatter) -> None:
    print(f"  {formatter.__class__.__name__}: {formatter.format(text)}")


print("\n--- Text Formatting Strategies ---")
sample = "the quick brown fox"
for fmt in [UpperCaseFormatter(), TitleCaseFormatter(), SlugFormatter()]:
    display_text(sample, fmt)


# =============================================================
# 3 - COMMAND PATTERN
# =============================================================
# PROBLEM:
#   You want to encapsulate a REQUEST as an OBJECT. This lets
#   you parameterize actions, queue them, log them, and most
#   importantly: UNDO and REDO them.
#
# REAL-WORLD ANALOGY — Restaurant Order Slip:
#   - You tell the waiter "I want a burger." The waiter doesn't
#     cook it immediately — they write an ORDER SLIP (command).
#   - The slip goes to the kitchen queue (command queue).
#   - The cook EXECUTES the order when ready.
#   - If you change your mind, the waiter can CANCEL the slip
#     (undo). You can also modify or reorder slips.
#   - The waiter, the slip, and the cook are all separate.
#
# HOW IT WORKS:
#   1. Command: an object with execute() and undo() methods.
#   2. Invoker: asks the command to carry out the request.
#   3. Receiver: the object that actually does the work.
#   4. Command History: a stack of executed commands for undo.
#
# WHEN TO USE:
#   - Undo/Redo functionality (text editors, drawing apps)
#   - Queuing operations (task schedulers)
#   - Logging operations (transaction logs)
#   - Macro recording (execute multiple commands as one)

print("\n" + "=" * 60)
print("COMMAND PATTERN")
print("=" * 60)


# --- Example 1: Text Editor with Undo/Redo ---

class TextDocument:
    """The RECEIVER — the object that actually holds the text
    and performs operations on it."""

    def __init__(self):
        self._content: str = ""

    @property
    def content(self) -> str:
        return self._content

    def insert(self, position: int, text: str) -> None:
        """Insert text at a specific position."""
        self._content = (
            self._content[:position] + text + self._content[position:]
        )

    def delete(self, position: int, length: int) -> str:
        """Delete 'length' characters starting at 'position'.
        Returns the deleted text (needed for undo)."""
        deleted = self._content[position:position + length]
        self._content = (
            self._content[:position] + self._content[position + length:]
        )
        return deleted


class Command(ABC):
    """Abstract base for all commands."""

    @abstractmethod
    def execute(self) -> None:
        pass

    @abstractmethod
    def undo(self) -> None:
        pass


class InsertCommand(Command):
    """Command to insert text into a document."""

    def __init__(
        self, document: TextDocument, position: int, text: str
    ):
        self._document = document
        self._position = position
        self._text = text

    def execute(self) -> None:
        self._document.insert(self._position, self._text)

    def undo(self) -> None:
        self._document.delete(self._position, len(self._text))

    def __repr__(self) -> str:
        return f"Insert(pos={self._position}, text='{self._text}')"


class DeleteCommand(Command):
    """Command to delete text from a document."""

    def __init__(
        self, document: TextDocument, position: int, length: int
    ):
        self._document = document
        self._position = position
        self._length = length
        self._deleted_text: str = ""  # Saved for undo

    def execute(self) -> None:
        self._deleted_text = self._document.delete(
            self._position, self._length
        )

    def undo(self) -> None:
        self._document.insert(self._position, self._deleted_text)

    def __repr__(self) -> str:
        return (
            f"Delete(pos={self._position}, len={self._length}, "
            f"deleted='{self._deleted_text}')"
        )


class TextEditor:
    """The INVOKER — manages commands and their history.
    Supports undo and redo."""

    def __init__(self):
        self._document = TextDocument()
        self._history: List[Command] = []
        self._redo_stack: List[Command] = []

    @property
    def text(self) -> str:
        return self._document.content

    def execute(self, command: Command) -> None:
        """Execute a command and add it to history."""
        command.execute()
        self._history.append(command)
        self._redo_stack.clear()  # New action clears redo stack

    def undo(self) -> None:
        """Undo the last command."""
        if self._history:
            command = self._history.pop()
            command.undo()
            self._redo_stack.append(command)
            print(f"  Undo: {command}")
        else:
            print("  Nothing to undo!")

    def redo(self) -> None:
        """Redo the last undone command."""
        if self._redo_stack:
            command = self._redo_stack.pop()
            command.execute()
            self._history.append(command)
            print(f"  Redo: {command}")
        else:
            print("  Nothing to redo!")

    def insert(self, position: int, text: str) -> None:
        """Convenience method: create and execute InsertCommand."""
        cmd = InsertCommand(self._document, position, text)
        self.execute(cmd)

    def delete(self, position: int, length: int) -> None:
        """Convenience method: create and execute DeleteCommand."""
        cmd = DeleteCommand(self._document, position, length)
        self.execute(cmd)


print("\n--- Text Editor with Undo/Redo ---")
editor = TextEditor()

editor.insert(0, "Hello")
print(f"  After insert 'Hello':    '{editor.text}'")

editor.insert(5, " World")
print(f"  After insert ' World':   '{editor.text}'")

editor.insert(5, " Beautiful")
print(f"  After insert ' Beautiful': '{editor.text}'")

editor.undo()
print(f"  Text after undo:         '{editor.text}'")

editor.undo()
print(f"  Text after undo:         '{editor.text}'")

editor.redo()
print(f"  Text after redo:         '{editor.text}'")

editor.delete(5, 6)  # Delete " World"
print(f"  After delete ' World':   '{editor.text}'")

editor.undo()
print(f"  Text after undo delete:  '{editor.text}'")


# --- Example 2: Macro Commands (composite commands) ---

class MacroCommand(Command):
    """A command that executes multiple commands in sequence.
    Undo reverses them in reverse order."""

    def __init__(self, commands: List[Command]):
        self._commands = commands

    def execute(self) -> None:
        for cmd in self._commands:
            cmd.execute()

    def undo(self) -> None:
        for cmd in reversed(self._commands):
            cmd.undo()

    def __repr__(self) -> str:
        return f"Macro({len(self._commands)} commands)"


print("\n--- Macro Command Example ---")
doc = TextDocument()
macro = MacroCommand([
    InsertCommand(doc, 0, "def hello():"),
    InsertCommand(doc, 12, "\n    print('Hi!')"),
    InsertCommand(doc, 29, "\n    return True"),
])
macro.execute()
print(f"  After macro execute:\n{doc.content}")

macro.undo()
print(f"  After macro undo: '{doc.content}'")


# --- Example 3: Command queue (task scheduler) ---

class CommandQueue:
    """Queues commands for later execution."""

    def __init__(self):
        self._queue: List[Command] = []

    def add(self, command: Command) -> None:
        self._queue.append(command)

    def execute_all(self) -> None:
        while self._queue:
            cmd = self._queue.pop(0)
            print(f"  Executing: {cmd}")
            cmd.execute()


print("\n--- Command Queue Example ---")
doc2 = TextDocument()
queue = CommandQueue()
queue.add(InsertCommand(doc2, 0, "First "))
queue.add(InsertCommand(doc2, 6, "Second "))
queue.add(InsertCommand(doc2, 13, "Third"))

print("  Queued 3 commands. Executing all:")
queue.execute_all()
print(f"  Result: '{doc2.content}'")


# =============================================================
# 4 - STATE PATTERN
# =============================================================
# PROBLEM:
#   An object's behavior changes dramatically depending on its
#   internal state. Without the State pattern, you end up with
#   massive if/elif blocks checking the current state everywhere.
#
# REAL-WORLD ANALOGY — Vending Machine:
#   - IDLE: waiting for money. You can insert coins.
#   - HAS_MONEY: money inserted. You can select a product.
#   - DISPENSING: product is being dispensed. Wait.
#   - OUT_OF_STOCK: can't do anything until restocked.
#   Each state responds DIFFERENTLY to the same actions
#   (insert coin, press button, etc.).
#
# HOW IT WORKS:
#   1. Define a State interface with methods for each action.
#   2. Create concrete State classes for each state.
#   3. The context (main object) delegates to its current state.
#   4. State objects can transition the context to a new state.
#
# WITHOUT STATE PATTERN (bad):
#   def press_button(self):
#       if self.state == "idle": print("Insert money first")
#       elif self.state == "has_money": self.dispense()
#       elif self.state == "dispensing": print("Please wait")
#       elif self.state == "out_of_stock": print("Sorry!")
#   # Every method has this same if/elif nightmare!
#
# WITH STATE PATTERN (good):
#   Each state is a class. The context just calls
#   self.state.press_button() and the right thing happens.
#
# WHEN TO USE:
#   - Finite state machines (game characters, UI components)
#   - Workflow systems (Draft -> Review -> Published)
#   - Protocol handling (TCP connection states)
#   - Any object with distinct behavioral modes

print("\n" + "=" * 60)
print("STATE PATTERN")
print("=" * 60)


# --- Example 1: Traffic Light ---

class TrafficLightState(ABC):
    """Abstract state for a traffic light."""

    @abstractmethod
    def display(self) -> str:
        """Return what the light shows."""
        pass

    @abstractmethod
    def next_state(self, light: "TrafficLight") -> None:
        """Transition the traffic light to the next state."""
        pass

    @abstractmethod
    def can_cars_go(self) -> bool:
        """Can cars proceed?"""
        pass


class RedState(TrafficLightState):
    def display(self) -> str:
        return "RED"

    def next_state(self, light: "TrafficLight") -> None:
        light.set_state(GreenState())

    def can_cars_go(self) -> bool:
        return False


class GreenState(TrafficLightState):
    def display(self) -> str:
        return "GREEN"

    def next_state(self, light: "TrafficLight") -> None:
        light.set_state(YellowState())

    def can_cars_go(self) -> bool:
        return True


class YellowState(TrafficLightState):
    def display(self) -> str:
        return "YELLOW"

    def next_state(self, light: "TrafficLight") -> None:
        light.set_state(RedState())

    def can_cars_go(self) -> bool:
        return False  # Should stop


class TrafficLight:
    """Context: the traffic light that delegates to its
    current state."""

    def __init__(self):
        self._state: TrafficLightState = RedState()

    def set_state(self, state: TrafficLightState) -> None:
        self._state = state

    def display(self) -> str:
        return self._state.display()

    def can_cars_go(self) -> bool:
        return self._state.can_cars_go()

    def change(self) -> None:
        """Advance to the next state."""
        self._state.next_state(self)


print("\n--- Traffic Light State Example ---")
light = TrafficLight()
for i in range(7):
    color = light.display()
    cars = "GO" if light.can_cars_go() else "STOP"
    print(f"  Light: {color:6s} -> Cars: {cars}")
    light.change()


# --- Example 2: Document Workflow ---

class DocumentState(ABC):
    """Abstract state for a document in a workflow."""

    @abstractmethod
    def edit(self, doc: "Document") -> str:
        pass

    @abstractmethod
    def review(self, doc: "Document") -> str:
        pass

    @abstractmethod
    def publish(self, doc: "Document") -> str:
        pass

    @abstractmethod
    def state_name(self) -> str:
        pass


class DraftState(DocumentState):
    def edit(self, doc: "Document") -> str:
        return "Editing the draft..."

    def review(self, doc: "Document") -> str:
        doc.set_state(ReviewState())
        return "Draft submitted for review."

    def publish(self, doc: "Document") -> str:
        return "Cannot publish — document is still a draft!"

    def state_name(self) -> str:
        return "DRAFT"


class ReviewState(DocumentState):
    def edit(self, doc: "Document") -> str:
        doc.set_state(DraftState())
        return "Sent back to draft for editing."

    def review(self, doc: "Document") -> str:
        return "Already in review!"

    def publish(self, doc: "Document") -> str:
        doc.set_state(PublishedState())
        return "Review passed — document published!"

    def state_name(self) -> str:
        return "REVIEW"


class PublishedState(DocumentState):
    def edit(self, doc: "Document") -> str:
        return "Cannot edit a published document!"

    def review(self, doc: "Document") -> str:
        return "No need to review — already published!"

    def publish(self, doc: "Document") -> str:
        return "Already published!"

    def state_name(self) -> str:
        return "PUBLISHED"


class Document:
    """A document that follows a Draft -> Review -> Published
    workflow. Behavior changes based on current state."""

    def __init__(self, title: str):
        self.title = title
        self._state: DocumentState = DraftState()

    def set_state(self, state: DocumentState) -> None:
        self._state = state

    @property
    def state_name(self) -> str:
        return self._state.state_name()

    def edit(self) -> str:
        return self._state.edit(self)

    def review(self) -> str:
        return self._state.review(self)

    def publish(self) -> str:
        return self._state.publish(self)


print("\n--- Document Workflow Example ---")
doc = Document("My Article")
print(f"  State: {doc.state_name}")
print(f"  edit():    {doc.edit()}")
print(f"  publish(): {doc.publish()}")
print(f"  review():  {doc.review()}")
print(f"  State: {doc.state_name}")
print(f"  edit():    {doc.edit()}")
print(f"  State: {doc.state_name}")
print(f"  review():  {doc.review()}")
print(f"  State: {doc.state_name}")
print(f"  publish(): {doc.publish()}")
print(f"  State: {doc.state_name}")
print(f"  edit():    {doc.edit()}")


# --- Example 3: Player character states ---

class PlayerState(ABC):
    @abstractmethod
    def handle_input(self, player: "Player", action: str) -> str:
        pass

    @abstractmethod
    def state_name(self) -> str:
        pass


class IdlePlayerState(PlayerState):
    def handle_input(self, player: "Player", action: str) -> str:
        if action == "move":
            player.set_state(RunningPlayerState())
            return "Started running!"
        elif action == "jump":
            player.set_state(JumpingPlayerState())
            return "Jumped!"
        return "Standing idle..."

    def state_name(self) -> str:
        return "IDLE"


class RunningPlayerState(PlayerState):
    def handle_input(self, player: "Player", action: str) -> str:
        if action == "stop":
            player.set_state(IdlePlayerState())
            return "Stopped running."
        elif action == "jump":
            player.set_state(JumpingPlayerState())
            return "Running jump!"
        return "Running..."

    def state_name(self) -> str:
        return "RUNNING"


class JumpingPlayerState(PlayerState):
    def handle_input(self, player: "Player", action: str) -> str:
        if action == "land":
            player.set_state(IdlePlayerState())
            return "Landed!"
        return "In the air — can't do that!"

    def state_name(self) -> str:
        return "JUMPING"


class Player:
    def __init__(self, name: str):
        self.name = name
        self._state: PlayerState = IdlePlayerState()

    def set_state(self, state: PlayerState) -> None:
        self._state = state

    def handle(self, action: str) -> str:
        result = self._state.handle_input(self, action)
        return f"[{self._state.state_name()}] {result}"


print("\n--- Player State Example ---")
player = Player("Hero")
for action in ["move", "jump", "move", "land", "stop", "jump", "land"]:
    print(f"  Action '{action}': {player.handle(action)}")


# =============================================================
# 5 - ITERATOR PATTERN
# =============================================================
# PROBLEM:
#   You have a collection of items and need to access them
#   one-by-one WITHOUT exposing the internal structure (is it
#   a list? a tree? a database? a file?).
#
# REAL-WORLD ANALOGY — TV Remote:
#   - You press "Next Channel" on your remote.
#   - You don't know HOW channels are stored internally
#     (array? linked list? satellite signal?).
#   - You just press the button and get the next channel.
#   - The remote is the ITERATOR — it provides a uniform
#     way to traverse channels regardless of storage.
#
# PYTHON'S ITERATOR PROTOCOL:
#   Python has a built-in iterator protocol:
#     __iter__() -> returns the iterator object (often self)
#     __next__() -> returns the next item, raises StopIteration
#                   when exhausted
#
#   Any object that implements these two methods can be used
#   in a for loop:  for item in my_object: ...
#
# WHEN TO USE:
#   - Custom collections (trees, graphs, linked lists)
#   - Lazy evaluation (generate items on demand, save memory)
#   - Streaming data (read from file/network one item at a time)
#   - Infinite sequences (generate forever, consumer decides when
#     to stop)

print("\n" + "=" * 60)
print("ITERATOR PATTERN")
print("=" * 60)


# --- Example 1: Custom Range-like Iterator ---

class CountUp:
    """A custom iterator that counts from start to stop (exclusive)
    by a given step. Similar to range(), but built from scratch
    to show how iterators work.

    Usage:
        for num in CountUp(1, 10, 2):
            print(num)  # 1, 3, 5, 7, 9
    """

    def __init__(self, start: int, stop: int, step: int = 1):
        self._start = start
        self._stop = stop
        self._step = step

    def __iter__(self):
        """Return a NEW iterator object each time.
        This allows multiple for-loops over the same CountUp."""
        return CountUpIterator(self._start, self._stop, self._step)


class CountUpIterator:
    """The actual iterator that tracks position."""

    def __init__(self, start: int, stop: int, step: int):
        self._current = start
        self._stop = stop
        self._step = step

    def __iter__(self):
        return self

    def __next__(self) -> int:
        if self._current >= self._stop:
            raise StopIteration
        value = self._current
        self._current += self._step
        return value


print("\n--- Custom Range Iterator ---")
counter = CountUp(1, 10, 2)
print(f"  First loop:  {list(counter)}")
print(f"  Second loop: {list(counter)}")  # Works again!


# --- Example 2: Fibonacci Iterator ---

class Fibonacci:
    """An iterator that generates Fibonacci numbers up to a max
    value. Demonstrates lazy evaluation — numbers are computed
    on demand, not stored in a list.

    Usage:
        for num in Fibonacci(100):
            print(num)  # 0, 1, 1, 2, 3, 5, 8, 13, 21, 34, 55, 89
    """

    def __init__(self, max_value: int):
        self._max_value = max_value

    def __iter__(self):
        a, b = 0, 1
        while a <= self._max_value:
            yield a  # 'yield' makes this a generator — simpler!
            a, b = b, a + b


print("\n--- Fibonacci Iterator ---")
print(f"  Fibonacci up to 100: {list(Fibonacci(100))}")
print(f"  Fibonacci up to 20:  {list(Fibonacci(20))}")


# --- Example 3: Infinite iterator with generator ---

def infinite_counter(start: int = 0):
    """A generator that counts forever. The consumer decides
    when to stop. This is LAZY EVALUATION — we never create
    an infinite list in memory."""
    current = start
    while True:
        yield current
        current += 1


print("\n--- Infinite Counter (first 10) ---")
counter = infinite_counter(100)
first_ten = [next(counter) for _ in range(10)]
print(f"  {first_ten}")


# --- Example 4: Custom collection with iterator ---

class Playlist:
    """A music playlist that supports iteration.
    Internally stores songs as a list, but consumers just
    use 'for song in playlist' without knowing that."""

    def __init__(self, name: str):
        self.name = name
        self._songs: List[str] = []

    def add_song(self, song: str) -> None:
        self._songs.append(song)

    def __iter__(self):
        """Iterate over songs in order."""
        return iter(self._songs)

    def __len__(self) -> int:
        return len(self._songs)

    def reversed_iter(self):
        """Iterate in reverse order — alternative traversal."""
        return reversed(self._songs)


print("\n--- Playlist Iterator ---")
playlist = Playlist("Road Trip")
playlist.add_song("Bohemian Rhapsody")
playlist.add_song("Hotel California")
playlist.add_song("Stairway to Heaven")
playlist.add_song("Comfortably Numb")

print("  Normal order:")
for song in playlist:
    print(f"    > {song}")

print("  Reversed:")
for song in playlist.reversed_iter():
    print(f"    > {song}")


# =============================================================
# 6 - TEMPLATE METHOD PATTERN
# =============================================================
# PROBLEM:
#   You have an algorithm with a fixed sequence of steps, but
#   some steps vary depending on the specific case. You want
#   to define the SKELETON once and let subclasses fill in
#   the varying parts.
#
# REAL-WORLD ANALOGY — Recipe Template:
#   Every recipe follows: 1) Prep ingredients, 2) Cook,
#   3) Plate and serve. The STRUCTURE is always the same.
#   But HOW you prep (chop vs blend), HOW you cook (bake vs
#   fry), and HOW you serve (bowl vs plate) varies per dish.
#   The template says WHAT to do; subclasses say HOW.
#
# HOW IT WORKS:
#   1. Base class defines a "template method" that calls steps
#      in order: step1() -> step2() -> step3().
#   2. Some steps are abstract (subclasses MUST implement them).
#   3. Some steps have default implementations (hooks) that
#      subclasses CAN override.
#   4. The template method itself is NOT meant to be overridden.
#
# WHEN TO USE:
#   - Frameworks (the framework defines the flow, you fill in
#     the specifics)
#   - Data processing pipelines (read -> transform -> write)
#   - Report generation (header -> body -> footer)
#   - Game loops (init -> update -> render)

print("\n" + "=" * 60)
print("TEMPLATE METHOD PATTERN")
print("=" * 60)


# --- Example 1: Data Mining Pipeline ---

class DataMiner(ABC):
    """Base class that defines the data mining template.

    The mine() method is the TEMPLATE METHOD — it defines
    the algorithm skeleton. Subclasses implement the
    varying steps.
    """

    def mine(self, source: str) -> dict:
        """Template method: defines the steps in order.
        Do NOT override this in subclasses!"""
        raw_data = self.extract(source)
        parsed_data = self.parse(raw_data)
        analyzed = self.analyze(parsed_data)
        report = self.format_report(analyzed)
        return report

    @abstractmethod
    def extract(self, source: str) -> str:
        """Step 1: Extract raw data from the source."""
        pass

    @abstractmethod
    def parse(self, raw_data: str) -> list:
        """Step 2: Parse raw data into structured format."""
        pass

    def analyze(self, data: list) -> dict:
        """Step 3: Analyze parsed data (default implementation).
        Subclasses CAN override this (it's a 'hook')."""
        return {
            "count": len(data),
            "data": data,
        }

    def format_report(self, analysis: dict) -> dict:
        """Step 4: Format the final report (default)."""
        return {
            "status": "complete",
            "results": analysis,
        }


class CSVDataMiner(DataMiner):
    """Mines data from CSV format."""

    def extract(self, source: str) -> str:
        # In real code, this would read a file.
        print(f"  [CSV] Extracting from: {source}")
        return "name,age\nAlice,30\nBob,25\nCharlie,35"

    def parse(self, raw_data: str) -> list:
        print("  [CSV] Parsing CSV data...")
        reader = csv.DictReader(io.StringIO(raw_data))
        return [row for row in reader]


class JSONDataMiner(DataMiner):
    """Mines data from JSON format."""

    def extract(self, source: str) -> str:
        print(f"  [JSON] Extracting from: {source}")
        return '[{"name":"Alice","age":30},{"name":"Bob","age":25}]'

    def parse(self, raw_data: str) -> list:
        print("  [JSON] Parsing JSON data...")
        return json.loads(raw_data)


class XMLDataMiner(DataMiner):
    """Mines data from a simplified XML-like format."""

    def extract(self, source: str) -> str:
        print(f"  [XML] Extracting from: {source}")
        return "<users><user>Alice,30</user><user>Bob,25</user></users>"

    def parse(self, raw_data: str) -> list:
        print("  [XML] Parsing XML data...")
        # Simplified parsing for demonstration:
        users = raw_data.replace("<users>", "").replace("</users>", "")
        items = users.split("</user>")
        result = []
        for item in items:
            item = item.replace("<user>", "").strip()
            if item:
                parts = item.split(",")
                result.append({"name": parts[0], "age": int(parts[1])})
        return result

    def analyze(self, data: list) -> dict:
        """Override: XML miner adds average age to analysis."""
        base = super().analyze(data)
        if data:
            avg_age = sum(int(d["age"]) for d in data) / len(data)
            base["average_age"] = avg_age
        return base


print("\n--- Data Mining Template Method ---")
for miner_class, source in [
    (CSVDataMiner, "data.csv"),
    (JSONDataMiner, "api/users.json"),
    (XMLDataMiner, "export.xml"),
]:
    miner = miner_class()
    report = miner.mine(source)
    print(f"  Report: {report}\n")


# --- Example 2: Game character turn ---

class GameCharacter(ABC):
    """Template for a game character's turn."""

    def __init__(self, name: str, hp: int):
        self.name = name
        self.hp = hp

    def take_turn(self, target: str) -> None:
        """Template method: defines the turn sequence."""
        print(f"\n  {self.name}'s turn:")
        self.prepare()
        self.attack(target)
        self.special_ability()
        self.end_turn()

    def prepare(self) -> None:
        """Hook: default preparation (can be overridden)."""
        print("    Preparing for battle...")

    @abstractmethod
    def attack(self, target: str) -> None:
        pass

    @abstractmethod
    def special_ability(self) -> None:
        pass

    def end_turn(self) -> None:
        print("    Turn ended.")


class Warrior(GameCharacter):
    def attack(self, target: str) -> None:
        print(f"    Swings sword at {target}! 25 damage.")

    def special_ability(self) -> None:
        print("    Shield Bash! Stuns enemy for 1 turn.")


class Mage(GameCharacter):
    def prepare(self) -> None:
        print("    Channeling mana...")

    def attack(self, target: str) -> None:
        print(f"    Casts Fireball at {target}! 40 damage.")

    def special_ability(self) -> None:
        print("    Heals self for 15 HP.")
        self.hp += 15


print("--- Game Character Template ---")
warrior = Warrior("Conan", 100)
mage = Mage("Gandalf", 60)
warrior.take_turn("Dragon")
mage.take_turn("Dragon")


# =============================================================
# 7 - CHAIN OF RESPONSIBILITY PATTERN
# =============================================================
# PROBLEM:
#   You have a request that could be handled by multiple objects.
#   You want to pass it along a CHAIN until one of them handles
#   it, without the sender knowing who will handle it.
#
# REAL-WORLD ANALOGY — Customer Support Escalation:
#   - You call customer support with a problem.
#   - Level 1 (Bot): handles simple FAQ questions.
#   - Level 2 (Agent): handles account issues.
#   - Level 3 (Supervisor): handles billing disputes.
#   - Level 4 (Manager): handles everything else.
#   - Your call moves UP the chain until someone can help.
#   - If nobody can help, the request is dropped or logged.
#
# HOW IT WORKS:
#   1. Define a Handler interface with handle() and set_next().
#   2. Each handler decides: "Can I handle this? If yes, do it.
#      If no, pass it to the next handler in the chain."
#   3. The client sends the request to the FIRST handler.
#
# WHEN TO USE:
#   - Middleware (web framework request processing)
#   - Event handling (event bubbling in UI)
#   - Validation chains (validate input step by step)
#   - Logging (different handlers for different severity levels)
#   - Authentication/authorization pipelines

print("\n" + "=" * 60)
print("CHAIN OF RESPONSIBILITY PATTERN")
print("=" * 60)


# --- Example 1: Logging System ---

class LogHandler(ABC):
    """Abstract handler in the logging chain."""

    DEBUG = 1
    INFO = 2
    WARNING = 3
    ERROR = 4
    CRITICAL = 5

    LEVEL_NAMES = {
        1: "DEBUG", 2: "INFO", 3: "WARNING",
        4: "ERROR", 5: "CRITICAL",
    }

    def __init__(self, level: int):
        self._level = level
        self._next_handler: Optional["LogHandler"] = None

    def set_next(self, handler: "LogHandler") -> "LogHandler":
        """Set the next handler in the chain. Returns the next
        handler for easy chaining: h1.set_next(h2).set_next(h3)"""
        self._next_handler = handler
        return handler

    def handle(self, level: int, message: str) -> None:
        """If this handler can process the level, do it.
        Then pass to the next handler regardless (so multiple
        handlers can process the same message)."""
        if level >= self._level:
            self.write(level, message)
        if self._next_handler:
            self._next_handler.handle(level, message)

    @abstractmethod
    def write(self, level: int, message: str) -> None:
        """Actually write the log message."""
        pass


class ConsoleHandler(LogHandler):
    """Logs to console (handles DEBUG and above)."""

    def write(self, level: int, message: str) -> None:
        level_name = self.LEVEL_NAMES.get(level, "UNKNOWN")
        print(f"    [CONSOLE] {level_name}: {message}")


class FileHandler(LogHandler):
    """Logs to file (handles WARNING and above).
    (Simulated — just prints with [FILE] prefix.)"""

    def write(self, level: int, message: str) -> None:
        level_name = self.LEVEL_NAMES.get(level, "UNKNOWN")
        print(f"    [FILE]    {level_name}: {message}")


class EmailHandler(LogHandler):
    """Sends email for critical errors (handles ERROR and above).
    (Simulated — just prints with [EMAIL] prefix.)"""

    def write(self, level: int, message: str) -> None:
        level_name = self.LEVEL_NAMES.get(level, "UNKNOWN")
        print(f"    [EMAIL]   {level_name}: {message}")


# Build the chain:
console_handler = ConsoleHandler(LogHandler.DEBUG)
file_handler = FileHandler(LogHandler.WARNING)
email_handler = EmailHandler(LogHandler.ERROR)

console_handler.set_next(file_handler).set_next(email_handler)

print("\n--- Logging Chain Example ---")

print("  Sending DEBUG message:")
console_handler.handle(LogHandler.DEBUG, "Variable x = 42")

print("\n  Sending WARNING message:")
console_handler.handle(LogHandler.WARNING, "Memory usage high")

print("\n  Sending ERROR message:")
console_handler.handle(LogHandler.ERROR, "Database connection failed")

print("\n  Sending CRITICAL message:")
console_handler.handle(LogHandler.CRITICAL, "System is on fire!")


# --- Example 2: Support Ticket Escalation ---

class SupportHandler(ABC):
    """Abstract support handler in escalation chain."""

    def __init__(self, name: str):
        self._name = name
        self._next: Optional["SupportHandler"] = None

    def set_next(self, handler: "SupportHandler") -> "SupportHandler":
        self._next = handler
        return handler

    def handle(self, ticket: dict) -> str:
        if self.can_handle(ticket):
            return self.process(ticket)
        elif self._next:
            print(f"    {self._name}: Cannot handle. Escalating...")
            return self._next.handle(ticket)
        else:
            return "No handler available for this ticket."

    @abstractmethod
    def can_handle(self, ticket: dict) -> bool:
        pass

    @abstractmethod
    def process(self, ticket: dict) -> str:
        pass


class BotSupport(SupportHandler):
    """Handles FAQ-type questions."""

    FAQ = ["password reset", "hours", "return policy"]

    def can_handle(self, ticket: dict) -> bool:
        return ticket.get("type") in self.FAQ

    def process(self, ticket: dict) -> str:
        return (
            f"    {self._name}: Here's our FAQ answer for "
            f"'{ticket['type']}'."
        )


class AgentSupport(SupportHandler):
    """Handles account and technical issues."""

    def can_handle(self, ticket: dict) -> bool:
        return ticket.get("severity", 0) <= 3

    def process(self, ticket: dict) -> str:
        return (
            f"    {self._name}: I'll help with your "
            f"'{ticket['type']}' issue."
        )


class SupervisorSupport(SupportHandler):
    """Handles billing and escalated issues."""

    def can_handle(self, ticket: dict) -> bool:
        return ticket.get("severity", 0) <= 7

    def process(self, ticket: dict) -> str:
        return (
            f"    {self._name}: Let me personally handle your "
            f"'{ticket['type']}' issue."
        )


class ManagerSupport(SupportHandler):
    """Handles everything — last resort."""

    def can_handle(self, ticket: dict) -> bool:
        return True

    def process(self, ticket: dict) -> str:
        return (
            f"    {self._name}: I'm the manager. I'll resolve "
            f"your '{ticket['type']}' issue immediately."
        )


# Build escalation chain:
bot = BotSupport("AutoBot")
agent = AgentSupport("Agent Smith")
supervisor = SupervisorSupport("Supervisor Jane")
manager = ManagerSupport("Manager Tom")

bot.set_next(agent).set_next(supervisor).set_next(manager)

print("\n--- Support Escalation Chain ---")

tickets = [
    {"type": "password reset", "severity": 1},
    {"type": "account locked", "severity": 3},
    {"type": "billing dispute", "severity": 5},
    {"type": "data breach", "severity": 10},
]

for ticket in tickets:
    print(f"\n  Ticket: {ticket}")
    result = bot.handle(ticket)
    print(result)


# --- Example 3: Input validation chain ---

class Validator(ABC):
    """Abstract validator in a validation chain."""

    def __init__(self):
        self._next: Optional["Validator"] = None

    def set_next(self, validator: "Validator") -> "Validator":
        self._next = validator
        return validator

    def validate(self, data: dict) -> List[str]:
        """Validate and collect ALL errors (don't stop at first)."""
        errors = self.check(data)
        if self._next:
            errors.extend(self._next.validate(data))
        return errors

    @abstractmethod
    def check(self, data: dict) -> List[str]:
        pass


class RequiredFieldsValidator(Validator):
    def __init__(self, fields: List[str]):
        super().__init__()
        self._fields = fields

    def check(self, data: dict) -> List[str]:
        errors = []
        for field in self._fields:
            if field not in data or not data[field]:
                errors.append(f"'{field}' is required.")
        return errors


class EmailFormatValidator(Validator):
    def check(self, data: dict) -> List[str]:
        email = data.get("email", "")
        if email and "@" not in email:
            return [f"'{email}' is not a valid email."]
        return []


class AgeRangeValidator(Validator):
    def check(self, data: dict) -> List[str]:
        age = data.get("age", 0)
        if age and (age < 0 or age > 150):
            return [f"Age {age} is out of valid range (0-150)."]
        return []


# Build validation chain:
validator = RequiredFieldsValidator(["name", "email", "age"])
validator.set_next(
    EmailFormatValidator()
).set_next(
    AgeRangeValidator()
)

print("\n\n--- Input Validation Chain ---")

test_inputs = [
    {"name": "Alice", "email": "alice@email.com", "age": 30},
    {"name": "", "email": "bad-email", "age": 200},
    {"name": "Bob", "email": "bob@mail.com", "age": 25},
]

for data in test_inputs:
    errors = validator.validate(data)
    status = "VALID" if not errors else f"INVALID: {errors}"
    print(f"  {data} -> {status}")


# =============================================================
# EXERCISES
# =============================================================
# Try these on your own! Each one practices a behavioral pattern.

print("\n" + "=" * 60)
print("EXERCISES")
print("=" * 60)

print("""
Exercise 1 - Observer: Chat Room
    Create a ChatRoom class (subject) and User class (observer).
    When a user sends a message, all OTHER users in the room
    receive the message. Users can join and leave the room.
    Use the EventEmitter pattern.

Exercise 2 - Strategy: Discount Calculator
    Create a PricingStrategy with these concrete strategies:
      - NoDiscount: returns original price
      - PercentageDiscount(percent): reduces by percent
      - FixedDiscount(amount): reduces by fixed amount
      - BuyOneGetOneFree: halves the price
    Create an Order class that can switch strategies.

Exercise 3 - Command: Drawing App
    Create a simple drawing app with commands:
      - DrawCircleCommand(canvas, x, y, radius)
      - DrawRectCommand(canvas, x, y, width, height)
    The Canvas stores drawn shapes as a list.
    Support undo (remove last shape) and redo.

Exercise 4 - State: ATM Machine
    Create an ATM with states:
      - IdleState: waiting for card (can insert card)
      - AuthenticatingState: verifying PIN (can enter PIN)
      - ReadyState: authenticated (can withdraw, check balance)
      - DispensingState: giving cash (automatic transition back)
    Each state responds differently to insert_card(), enter_pin(),
    withdraw(), and eject_card().

Exercise 5 - Chain of Responsibility: Discount Approval
    A purchase requires approval based on amount:
      - Team Lead: can approve up to $1,000
      - Department Head: up to $10,000
      - VP: up to $100,000
      - CEO: any amount
    Build a chain. For each purchase, print who approved it.
""")


# =============================================================
# SUMMARY TABLE
# =============================================================
print("=" * 60)
print("BEHAVIORAL PATTERNS — QUICK REFERENCE")
print("=" * 60)
print("""
  Pattern         | Core Idea
  ----------------+--------------------------------------
  Observer        | "Hey everyone, something changed!"
  Strategy        | "Let me swap HOW I do this."
  Command         | "Save this action; run/undo later."
  State           | "I act differently based on my mood."
  Iterator        | "Give me the next item, please."
  Template Method | "Follow these steps, fill in blanks."
  Chain of Resp.  | "I can't handle it; pass it along."
""")

print("All behavioral pattern examples completed successfully!")
