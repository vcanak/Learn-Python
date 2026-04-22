"""
SOLUTION 12: The Secure Locker Room

Why we need access levels:
- Not every piece of data should be handled the same way.
- Some information can be public, some is meant only for subclasses or
  internal helpers, and some should stay hidden inside the class.

Purpose of this exercise:
- Show how Python communicates intent with public names, protected names
  using a single underscore, and private names using double underscores.

Simple analogy:
- A locker has a number on the outside for everyone to see, a staff note
  that employees understand, and a PIN code that should stay hidden.

Three different approaches demonstrated.
"""

# ============================================================
# APPROACH 1: Direct demonstration of access levels
# ============================================================
# Why this approach:
# This version is intentionally simple so the difference between public,
# protected, and private members is easy to spot at a glance.
# Analogy: the first day of using lockers at a club, where you label the
# obvious parts clearly before adding extra security features.
class LockerV1:
    def __init__(self, locker_id, location, owner_name, pin):
        self.locker_id = locker_id
        self.location = location
        self._owner_name = owner_name
        self.__pin = pin
        self.__items = []

    def verify_pin(self, pin):
        return self.__pin == pin

    def add_item(self, item, pin):
        if not self.verify_pin(pin):
            print("Access denied! Wrong PIN.")
            return False
        self.__items.append(item)
        print(f"{item} added to locker {self.locker_id}.")
        return True

    def remove_item(self, item, pin):
        if not self.verify_pin(pin):
            print("Access denied! Wrong PIN.")
            return False
        if item not in self.__items:
            print(f"{item} is not in locker {self.locker_id}.")
            return False
        self.__items.remove(item)
        print(f"{item} removed from locker {self.locker_id}.")
        return True

    def public_info(self):
        return f"Locker {self.locker_id} at {self.location}"

    def _item_count(self):
        return len(self.__items)


class VIPLockerV1(LockerV1):
    def __init__(self, locker_id, location, owner_name, pin, insurance_limit):
        super().__init__(locker_id, location, owner_name, pin)
        self.insurance_limit = insurance_limit

    def change_owner(self, new_name):
        old_name = self._owner_name
        self._owner_name = new_name
        print(f"Owner changed from {old_name} to {new_name}.")

    def locker_summary(self):
        return (
            f"VIPLocker {self.locker_id} | Owner: {self._owner_name} | "
            f"Insurance: {self.insurance_limit} TL | Items: {self._item_count()}"
        )


# ============================================================
# APPROACH 2: Protected helper methods and private history
# ============================================================
# Why this approach:
# Once the basics are clear, we move repeated security logic into helper
# methods and add a private history so the class can track internal events
# without exposing them directly.
# Analogy: a locker system that now keeps an internal security log while
# still showing only safe information to the outside world.
class LockerV2:
    def __init__(self, locker_id, location, owner_name, pin):
        self.locker_id = locker_id
        self.location = location
        self._owner_name = owner_name
        self.__pin = pin
        self.__items = []
        self.__history = []

    def _authorize(self, pin):
        success = self.__pin == pin
        self.__history.append(f"PIN check: {'OK' if success else 'FAIL'}")
        return success

    def verify_pin(self, pin):
        return self._authorize(pin)

    def add_item(self, item, pin):
        if not self._authorize(pin):
            raise PermissionError("Wrong PIN!")
        self.__items.append(item)
        self.__history.append(f"Added: {item}")

    def remove_item(self, item, pin):
        if not self._authorize(pin):
            raise PermissionError("Wrong PIN!")
        if item not in self.__items:
            raise ValueError(f"{item} is not in the locker.")
        self.__items.remove(item)
        self.__history.append(f"Removed: {item}")

    def public_info(self):
        return f"Locker {self.locker_id} at {self.location}"

    def _item_count(self):
        return len(self.__items)

    def activity_log(self):
        return self.__history.copy()


class VIPLockerV2(LockerV2):
    def __init__(self, locker_id, location, owner_name, pin, insurance_limit):
        super().__init__(locker_id, location, owner_name, pin)
        self.insurance_limit = insurance_limit

    def change_owner(self, new_name):
        self._owner_name = new_name

    def locker_summary(self):
        return (
            f"VIPLocker {self.locker_id} | Owner: {self._owner_name} | "
            f"Insurance: {self.insurance_limit} TL | Items: {self._item_count()}"
        )


# ============================================================
# APPROACH 3: Using __slots__ with hidden internals
# ============================================================
# Why this approach:
# This version shows a slightly more controlled design. The object keeps a
# fixed set of attributes and still protects sensitive data with private
# names.
# Analogy: a locker with a built-in panel that only has a fixed number of
# compartments, so random extra pieces cannot be stuffed into it.
class LockerV3:
    __slots__ = ("locker_id", "location", "_owner_name", "_LockerV3__pin", "_LockerV3__items")

    def __init__(self, locker_id, location, owner_name, pin):
        self.locker_id = locker_id
        self.location = location
        self._owner_name = owner_name
        self.__pin = pin
        self.__items = []

    def verify_pin(self, pin):
        return self.__pin == pin

    def add_item(self, item, pin):
        if not self.verify_pin(pin):
            return False
        self.__items.append(item)
        return True

    def remove_item(self, item, pin):
        if not self.verify_pin(pin):
            return False
        if item not in self.__items:
            return False
        self.__items.remove(item)
        return True

    def public_info(self):
        return f"Locker {self.locker_id} at {self.location}"

    def _item_count(self):
        return len(self.__items)

    def __repr__(self):
        return f"Locker('{self.locker_id}', '{self.location}', owner='{self._owner_name}')"


class VIPLockerV3(LockerV3):
    __slots__ = ("insurance_limit",)

    def __init__(self, locker_id, location, owner_name, pin, insurance_limit):
        super().__init__(locker_id, location, owner_name, pin)
        self.insurance_limit = insurance_limit

    def change_owner(self, new_name):
        self._owner_name = new_name

    def locker_summary(self):
        return (
            f"VIPLocker {self.locker_id} | Owner: {self._owner_name} | "
            f"Insurance: {self.insurance_limit} TL | Items: {self._item_count()}"
        )


# ============================================================
# TEST
# ============================================================
if __name__ == "__main__":
    print("=== Approach 1: Direct Access-Level Demo ===")
    locker1 = LockerV1("A-101", "Ground Floor", "Zeynep", "1234")
    vip1 = VIPLockerV1("VIP-7", "Lobby", "Mert", "9999", 50000)
    print(locker1.locker_id)
    print(locker1.public_info())
    locker1.add_item("Passport", "1234")
    locker1.add_item("Phone Charger", "0000")
    print(locker1.verify_pin("1234"))
    vip1.add_item("Watch", "9999")
    vip1.change_owner("Mert Yıldız")
    print(vip1.locker_summary())
    vip1.remove_item("Watch", "9999")
    print(vip1.locker_summary())
    try:
        print(locker1.__pin)
    except AttributeError as e:
        print(f"Direct private access blocked: {e}")

    print("\n=== Approach 2: Protected Helpers + Private History ===")
    locker2 = LockerV2("B-204", "First Floor", "Elif", "5555")
    vip2 = VIPLockerV2("VIP-9", "Reception", "Can", "7777", 80000)
    locker2.add_item("Tablet", "5555")
    try:
        locker2.remove_item("Phone", "5555")
    except ValueError as e:
        print(f"Error caught: {e}")
    vip2.add_item("Camera", "7777")
    vip2.change_owner("Can Demir")
    print(vip2.locker_summary())
    print(f"Activity log: {locker2.activity_log()}")

    print("\n=== Approach 3: Slots + Hidden Internals ===")
    locker3 = LockerV3("C-310", "Second Floor", "Ayse", "2468")
    vip3 = VIPLockerV3("VIP-12", "VIP Hall", "Kerem", "1357", 120000)
    locker3.add_item("Notebook", "2468")
    print(locker3.public_info())
    print(repr(locker3))
    vip3.add_item("Jewelry Box", "1357")
    vip3.change_owner("Kerem Arslan")
    print(vip3.locker_summary())
