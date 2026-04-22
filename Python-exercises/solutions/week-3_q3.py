# EXERCISE 3
# Customer class — Instance Methods, Lists, and Built-in Functions
#
# PROBLEM SUMMARY:
# Create a Customer class that stores a customer's name and a list of item
# costs. Provide methods to retrieve items, add items, calculate total cost,
# and find the cheapest product.
#
# KEY CONCEPTS COVERED:
# - Instance attributes (name, items) unique to each Customer
# - Instance methods that return values (getter pattern)
# - Using Python built-ins: sum(), min()
# - Collecting user input inside a loop
# ============================================================================


class Customer:
    def __init__(self, name):
        # 'name' is a string — the customer's name.
        self.name = name

        # 'items' is a list that will hold numeric costs.
        # IMPORTANT: We create this list inside __init__ so that each
        # Customer gets its OWN separate list. If we put it at the class
        # level (like employee_list in Exercise 2), every customer would
        # share the same list — that is NOT what we want here.
        self.items = []

    def get_items(self):
        # Returns the full list of item costs for this customer.
        # This is a simple "getter" method — it just exposes the data.
        #
        # WHY use a getter instead of accessing self.items directly?
        #   - Encapsulation: the caller doesn't need to know that items
        #     are stored in a plain list. You could change the internal
        #     representation later without breaking external code.
        #   - In many languages getters are required. In Python they are
        #     optional, but using them is still good practice in exercises.
        return self.items

    def add_item(self, item):
        # Adds a single item cost to this customer's items list.
        # 'item' should be a number (int or float).
        self.items.append(item)

    def get_cost(self):
        # sum() is a built-in Python function that adds up all elements
        # in an iterable (list, tuple, etc.).
        # Example: sum([10, 25, 5]) => 40
        return sum(self.items)

    def get_cheapest_product(self):
        # min() is a built-in Python function that returns the smallest
        # element in an iterable.
        # Example: min([10, 25, 5]) => 5
        #
        # WARNING: min() raises ValueError if the list is empty.
        # In this exercise we are guaranteed 5 items, so it is safe.
        return min(self.items)


# ============================================================================
# MAIN CODE
# ============================================================================

# Ask for the customer's name
name = input("Enter customer name: ")

# Create a Customer object — __init__ runs and sets up name + empty items list
customer = Customer(name)

# Collect 5 item costs from the user
for i in range(5):
    # int() converts the string from input() into an integer.
    # If you need to support decimal prices, use float() instead.
    item = int(input(f"Enter cost of item {i + 1}: "))
    customer.add_item(item)

# Display results using the class methods
print(f"Customer items: {customer.get_items()}")
print(f"Total cost: {customer.get_cost()}")
print(f"Cheapest product: {customer.get_cheapest_product()}")


# ============================================================================
# ALTERNATIVE APPROACH 1 — Accept float input for decimal prices
# ============================================================================
# Replace int(input(...)) with float(input(...)) to support prices like 9.99.
# The rest of the code works identically because sum() and min() handle
# both int and float.
#
# ============================================================================
# ALTERNATIVE APPROACH 2 — Using properties instead of getter methods
# ============================================================================
# Python has a built-in @property decorator that lets you access a method
# as if it were an attribute:
#
#   class Customer:
#       def __init__(self, name):
#           self.name = name
#           self.items = []
#
#       @property
#       def cost(self):
#           return sum(self.items)
#
#       @property
#       def cheapest(self):
#           return min(self.items) if self.items else None
#
#   c = Customer("Alice")
#   c.items.append(10)
#   print(c.cost)       # 10  — no parentheses needed!
#   print(c.cheapest)   # 10
#
# ============================================================================
# ALTERNATIVE APPROACH 3 — Without a class (purely functional)
# ============================================================================
# You do NOT always need a class. For a simple script you could use plain
# data structures:
#
#   items = []
#   for i in range(5):
#       items.append(int(input(f"Item {i+1}: ")))
#   print(f"Total: {sum(items)}, Cheapest: {min(items)}")
#
# Classes shine when you have MULTIPLE customers or need to pass customer
# data around your program in an organized way.
#
# ============================================================================
# COMMON MISTAKES TO AVOID
# ============================================================================
# 1. Putting self.items = [] at the CLASS level instead of inside __init__.
#    That would make all customers share one list (see Exercise 2 for why).
#
# 2. Forgetting to convert input() to a number. input() always returns a
#    string. sum(["10", "20"]) raises TypeError — you need integers/floats.
#
# 3. Calling min() on an empty list. Always make sure the list has at least
#    one element, or guard with: min(items) if items else None.
#
# BEGINNER TIP:
# Try adding a __str__ method to the class so you can print(customer)
# and get a nice summary. Example:
#   def __str__(self):
#       return f"Customer({self.name}, items={self.items})"
