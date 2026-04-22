"""
QUESTION 12: The Secure Locker Room

At a private sports club, members store their belongings in digital lockers.
The club manager, Selim, wants a system where some information is openly
visible, some is only meant for subclasses and staff tools, and some should
stay hidden inside the class itself.

He wants this exercise to demonstrate how Python handles public, protected,
and private members.

Here's what Selim needs:

- A Locker class with:
    - public attributes: locker_id and location
    - a protected attribute: _owner_name
    - private attributes: __pin and __items
- The Locker class should have:
    - verify_pin(pin) -> returns True if the PIN is correct
    - add_item(item, pin) -> adds an item only if the PIN is correct
    - remove_item(item, pin) -> removes an item only if the PIN is correct
    - public_info() -> returns:
        "Locker A-101 at Ground Floor"
- A VIPLocker subclass with an extra public attribute: insurance_limit
- VIPLocker should have:
    - change_owner(new_name) -> updates the protected _owner_name
    - locker_summary() -> returns a string showing the locker id, owner,
      insurance limit, and how many items are stored, WITHOUT exposing
      the private PIN or the raw private item list
- The private PIN should not be accessible directly from outside in normal
  usage (e.g. locker.__pin should fail).

Create both classes and demonstrate how public, protected, and private
members behave in Python.

Test with:
    locker = Locker("A-101", "Ground Floor", "Zeynep", "1234")
    vip = VIPLocker("VIP-7", "Lobby", "Mert", "9999", 50000)

    print(locker.locker_id)           # public access should work
    print(locker.public_info())
    locker.add_item("Passport", "1234")
    locker.add_item("Phone Charger", "0000")   # wrong PIN
    print(locker.verify_pin("1234"))           # True

    vip.add_item("Watch", "9999")
    vip.change_owner("Mert Yıldız")
    print(vip.locker_summary())
    vip.remove_item("Watch", "9999")
    print(vip.locker_summary())

    # print(locker.__pin)  # should fail

OOP Concepts: Public, protected, and private members, name mangling, inheritance, encapsulation
"""
