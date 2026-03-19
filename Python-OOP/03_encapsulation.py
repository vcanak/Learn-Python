"""
=============================================================
  TOPIC 3 — ENCAPSULATION  (Kapsulleme)
=============================================================
Encapsulation is the practice of:
  1. Bundling data + methods that operate on that data together.
  2. Restricting direct access to some of an object's internals.

WHY does this matter?
  - Prevents accidental corruption of internal state.
    Example: if someone sets account.balance = -9999 directly,
    the bank account is broken.  With encapsulation, they MUST
    use withdraw(), which has safety checks.
  - Lets you change internal implementation without breaking
    external code that uses the class.
  - Makes the public interface clear: "use THESE methods;
    don't touch the internals."

Python's Access Convention
--------------------------
Unlike Java or C++, Python has NO strict access modifiers.
Instead, it uses NAMING CONVENTIONS to signal intent:

  public      name        -> accessible everywhere (default)
  protected   _name       -> "please don't touch" (convention only)
  private     __name      -> name-mangled to _ClassName__name
                             (harder to access, but NOT truly private)

Python trusts the developer ("we're all consenting adults").
The underscore conventions signal INTENT, not enforcement.
"""

import hashlib


# =============================================================
# 1 - Public Attributes (no underscore)
# =============================================================
# Public attributes have no underscore prefix.
# Anyone can read or write them freely.
# USE WHEN: the attribute is part of the intentional interface
# and there's no reason to restrict access.

class Car:
    def __init__(self, brand, model, year):
        self.brand = brand   # public -- anyone can read/write
        self.model = model   # public
        self.year = year     # public


car = Car("Toyota", "Corolla", 2023)
print(car.brand)        # Toyota  -- direct access OK
car.brand = "Honda"     # changed from outside -- no protection
print(car.brand)        # Honda
print()


# =============================================================
# 2 - Protected Attributes (single underscore _)
# =============================================================
# A single underscore prefix is a CONVENTION saying:
# "This is an internal detail.  Use at your own risk."
#
# Python does NOT enforce this -- it's purely a signal to
# other developers.  Your IDE may also show warnings.
#
# USE WHEN: the attribute is for internal use by the class
# and its subclasses, but you don't need strict hiding.

class BankAccount:
    def __init__(self, owner, balance):
        self.owner = owner
        self._balance = balance        # protected -- "don't touch directly"
        self._transactions = []        # protected

    def deposit(self, amount):
        """The SAFE way to add money -- with validation."""
        if amount <= 0:
            raise ValueError("Deposit must be positive")
        self._balance += amount
        self._transactions.append(f"+{amount}")

    def withdraw(self, amount):
        """The SAFE way to remove money -- checks funds first."""
        if amount > self._balance:
            raise ValueError("Insufficient funds")
        self._balance -= amount
        self._transactions.append(f"-{amount}")

    def get_balance(self):
        """Public method -- the INTENDED way to check balance."""
        return self._balance

    def get_statement(self):
        """Public method -- returns a summary string."""
        return (f"Owner: {self.owner}, Balance: ${self._balance}, "
                f"Transactions: {self._transactions}")


acc = BankAccount("Alice", 1000)
acc.deposit(500)
acc.withdraw(200)
print(acc.get_balance())     # 1300  -- public interface
print(acc.get_statement())

# You CAN access _balance directly -- Python won't stop you.
# But the underscore is saying: "Please use get_balance() instead."
print(acc._balance)          # 1300  -- works, but you shouldn't
print()


# =============================================================
# 3 - Private Attributes (double underscore __)
# =============================================================
# A double underscore prefix triggers "name mangling":
#   __attr  becomes  _ClassName__attr  internally.
#
# This makes ACCIDENTAL access harder (typos won't work),
# but it's still reachable if you know the mangled name.
#
# PURPOSE: prevent subclasses from accidentally overriding
# an attribute with the same name.  It's NOT about security.

class SecureVault:
    def __init__(self, code):
        self.__code = code          # private (name-mangled)
        self.__attempts = 0

    def unlock(self, entered_code):
        """Try to unlock the vault with the given code."""
        self.__attempts += 1
        if entered_code == self.__code:
            print("Vault unlocked!")
            self.__attempts = 0
            return True
        else:
            print(f"Wrong code. Attempt #{self.__attempts}")
            if self.__attempts >= 3:
                print("  Account locked after 3 failed attempts!")
            return False


vault = SecureVault("1234")
vault.unlock("0000")     # Wrong code. Attempt #1
vault.unlock("1111")     # Wrong code. Attempt #2
vault.unlock("1234")     # Vault unlocked!

# Direct access FAILS because of name mangling:
try:
    print(vault.__code)
except AttributeError as e:
    print(f"Cannot access __code: {e}")

# But name-mangling is NOT true security -- you CAN still reach it
# using the mangled name (_ClassName__attribute):
print(f"Mangled name: {vault._SecureVault__code}")  # "1234"
# This is by design -- Python doesn't try to enforce hard privacy.
print()


# =============================================================
# 4 - Properties as Encapsulation Tools
# =============================================================
# Properties combine the CLEAN SYNTAX of attribute access
# (obj.email) with the SAFETY of validation (setter checks).
#
# From the caller's perspective, it looks like a normal attribute.
# Behind the scenes, getter/setter methods run automatically.

class User:
    """A user with validated email and age.

    When we write self.email = email inside __init__, it goes
    through the @email.setter, so validation runs immediately
    -- even during object creation!
    """

    def __init__(self, username, email, age):
        self.username = username
        self.email = email       # goes through @email.setter
        self.age = age           # goes through @age.setter

    @property
    def email(self):
        """Getter: returns the stored email."""
        return self._email

    @email.setter
    def email(self, value):
        """Setter: validates that the email looks reasonable."""
        if "@" not in value or "." not in value:
            raise ValueError(f"Invalid email: {value}")
        self._email = value

    @property
    def age(self):
        """Getter: returns the stored age."""
        return self._age

    @age.setter
    def age(self, value):
        """Setter: validates that age is a reasonable integer."""
        if not isinstance(value, int) or value < 0 or value > 150:
            raise ValueError(f"Invalid age: {value}")
        self._age = value


user = User("alice", "alice@example.com", 25)
print(f"{user.username}, {user.email}, age {user.age}")

user.age = 30   # setter validates -> OK
print(f"New age: {user.age}")

try:
    user.email = "not-an-email"
except ValueError as e:
    print(f"Validation error: {e}")

try:
    user.age = -5
except ValueError as e:
    print(f"Validation error: {e}")
print()


# =============================================================
# 5 - Encapsulation with Read-Only Properties
# =============================================================
# If you define a @property getter WITHOUT a setter,
# the attribute becomes READ-ONLY.  Trying to set it
# raises AttributeError.

class ImmutablePoint:
    """A point whose coordinates cannot be changed after creation.

    This is useful when you want to guarantee that the data
    never changes -- for example, in a geometry library where
    points should be constant.
    """

    def __init__(self, x, y):
        self._x = x
        self._y = y

    @property
    def x(self):
        return self._x

    @property
    def y(self):
        return self._y

    # No setter -> read-only!

    def __str__(self):
        return f"ImmutablePoint({self._x}, {self._y})"


p = ImmutablePoint(3, 7)
print(p.x, p.y)   # 3 7

try:
    p.x = 10   # AttributeError: can't set attribute
except AttributeError as e:
    print(f"Read-only: {e}")
print()


# =============================================================
# 6 - Practical Example: Password Manager
# =============================================================
# This example shows WHY encapsulation matters in practice.
# Passwords are hashed (one-way transformation) before storing.
# The plaintext password is NEVER kept -- so even if someone
# accesses the internal dict, they can't see the real passwords.

class PasswordManager:
    """Stores hashed passwords -- the plaintext is never kept.

    The __passwords dict is private.  The only way to interact
    with it is through the public methods: add_user() and verify().
    This prevents accidental exposure of password hashes.
    """

    def __init__(self):
        self.__passwords = {}   # private: {username: hashed_pw}

    @staticmethod
    def _hash(password):
        """Protected helper -- hashes a password string.

        Uses SHA-256 to create a one-way hash.  You can't
        reverse a hash to get the original password.
        """
        return hashlib.sha256(password.encode()).hexdigest()

    def add_user(self, username, password):
        """Register a new user with a hashed password."""
        if username in self.__passwords:
            raise ValueError(f"User '{username}' already exists")
        self.__passwords[username] = self._hash(password)
        print(f"  User '{username}' added.")

    def verify(self, username, password):
        """Check if a password matches the stored hash."""
        stored = self.__passwords.get(username)
        if stored is None:
            return False
        return stored == self._hash(password)

    @property
    def user_count(self):
        """Read-only property: number of registered users."""
        return len(self.__passwords)


pm = PasswordManager()
pm.add_user("alice", "s3cret!")
pm.add_user("bob", "hunter2")

print(f"Verify alice correct: {pm.verify('alice', 's3cret!')}")  # True
print(f"Verify alice wrong:   {pm.verify('alice', 'wrong')}")    # False
print(f"Total users: {pm.user_count}")

# Cannot access __passwords directly:
try:
    print(pm.__passwords)
except AttributeError:
    print("Cannot access __passwords -- encapsulation works!")
print()


# =============================================================
# 7 - Summary Table
# =============================================================
# +------------+--------------+--------------------------------+
# | Convention | Example      | Access                         |
# +------------+--------------+--------------------------------+
# | public     | self.name    | Anywhere                       |
# | protected  | self._name   | Anywhere (convention: internal)|
# | private    | self.__name  | Name-mangled: _Class__name     |
# | property   | @property    | Controlled get/set/delete      |
# +------------+--------------+--------------------------------+


# =============================================================
#  EXERCISES
# =============================================================
"""
EXERCISE 1 - Encapsulated GradeBook
-------------------------------------
Create a class `GradeBook` where:
  - grades are stored privately (__grades as a list)
  - add_grade(grade) validates: must be 0-100
  - average -> read-only property
  - highest -> read-only property
  - lowest -> read-only property
  - grade_count -> read-only property
  - You CANNOT access or modify __grades from outside


EXERCISE 2 - Inventory Item
-----------------------------
Create a class `InventoryItem` with:
  - _name (protected), _quantity (protected), _price (protected)
  - Properties for each with validation:
    - name: non-empty string
    - quantity: non-negative integer
    - price: positive float
  - Method total_value() -> quantity * price
  - Try to set invalid values and verify errors are raised


EXERCISE 3 - Login System
---------------------------
Create a class `LoginSystem` with:
  - Private dict __users storing {username: hashed_password}
  - Private dict __failed_attempts tracking failed logins
  - register(username, password) -- password must be 8+ characters
  - login(username, password) -- locks account after 3 failures
  - is_locked(username) -> True if locked
  - reset_attempts(username) -- admin function to unlock
  - All internal state must be inaccessible via simple attribute access


EXERCISE 4 - Immutable Config
-------------------------------
Create a class `FrozenConfig` that:
  - Takes a dict in __init__
  - Stores it privately
  - Provides read-only access for each key (hint: override __getattr__)
  - Raises AttributeError if you try to set anything after __init__
    (hint: override __setattr__)

  cfg = FrozenConfig({"host": "localhost", "port": 8080})
  print(cfg.host)       # "localhost"
  cfg.host = "other"    # AttributeError!


EXERCISE 5 - Wallet
---------------------
Create a class `Wallet` with:
  - Private __balance (starts at 0)
  - Private __history (list of all transactions)
  - add_money(amount) -- positive only
  - spend(amount) -- cannot exceed balance
  - balance -> read-only property
  - history -> returns a COPY of __history (so external code
    can't modify the internal list)
  - undo_last() -- reverses the last transaction
"""
