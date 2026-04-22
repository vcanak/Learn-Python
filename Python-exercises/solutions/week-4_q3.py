# Exercise 3: Car Inventory
#
# PROBLEM SUMMARY:
# Create a Car class that manages a car inventory with class-level lists
# for models and prices. Use @staticmethod to list models and inventory.
#
# KEY CONCEPTS COVERED:
# - @staticmethod — a method that belongs to the class but does NOT receive
#   'self' or 'cls' automatically
# - Class attributes for shared state
# - zip() for parallel iteration
# - The difference between @staticmethod and @classmethod
# ============================================================================


class Car:
    # CLASS-LEVEL LISTS — shared by all Car instances.
    models = []
    prices = []

    def __init__(self, model, price):
        # INSTANCE ATTRIBUTES — specific to this car.
        self.model = model
        self.price = price

        # AUTO-REGISTER into the class-level lists.
        # We use Car.models (not self.models) to be explicit that we are
        # modifying the shared class attribute.
        Car.models.append(model)
        Car.prices.append(price)

    # ------------------------------------------------------------------
    # @staticmethod: does NOT receive 'self' or 'cls' as its first
    # parameter. It is essentially a regular function that lives inside
    # the class for organizational purposes.
    #
    # WHY @staticmethod here instead of @classmethod?
    # The exercise specifically asks for static methods. In practice,
    # @classmethod would be slightly better because it uses 'cls' instead
    # of hard-coding 'Car'. But @staticmethod works fine when you don't
    # need inheritance support.
    #
    # COMPARISON:
    #   @staticmethod  -> def list_models():        # no auto parameter
    #   @classmethod   -> def list_models(cls):      # receives the class
    #   instance method -> def list_models(self):     # receives the instance
    # ------------------------------------------------------------------

    @staticmethod
    def list_models():
        """Print every car model, one per line."""
        print("All car models:")
        for model in Car.models:
            print(model)

    @staticmethod
    def list_inventory():
        """Print every car model with its price."""
        print("\nCar inventory:")
        # zip() pairs Car.models and Car.prices element by element:
        #   zip(["T", "B"], [79999, 60999]) => [("T", 79999), ("B", 60999)]
        for model, price in zip(Car.models, Car.prices):
            print(f"{model}: {price}")


# ============================================================================
# MAIN CODE
# ============================================================================

# Ask the user how many cars to add
n = int(input("How many cars? "))

for _ in range(n):
    # '_' means we do not need the loop counter variable itself.
    model = input("Model: ")
    price = float(input("Price: "))

    # Creating the Car instance triggers __init__, which auto-registers
    # the model and price. We don't need to save the instance to a variable
    # because the class-level lists already capture the data.
    Car(model, price)

# Call static methods on the CLASS (not on an instance)
Car.list_models()
Car.list_inventory()


# ============================================================================
# ALTERNATIVE APPROACH 1 — Using @classmethod instead of @staticmethod
# ============================================================================
# @classmethod is often preferred because it uses 'cls' rather than
# hard-coding 'Car'. This matters when you use inheritance:
#
#   class Car:
#       models = []
#       prices = []
#
#       @classmethod
#       def list_models(cls):
#           print("All car models:")
#           for model in cls.models:
#               print(model)
#
# If you later create class ElectricCar(Car), calling
# ElectricCar.list_models() would correctly use ElectricCar's own lists
# (if overridden) instead of always looking at Car.
#
# ============================================================================
# ALTERNATIVE APPROACH 2 — Store Car objects in a single registry
# ============================================================================
# Instead of two parallel lists, keep a single list of Car objects:
#
#   class Car:
#       registry = []
#
#       def __init__(self, model, price):
#           self.model = model
#           self.price = price
#           Car.registry.append(self)
#
#       @classmethod
#       def list_models(cls):
#           for car in cls.registry:
#               print(car.model)
#
#       @classmethod
#       def list_inventory(cls):
#           for car in cls.registry:
#               print(f"{car.model}: {car.price}")
#
# This avoids parallel lists getting out of sync and is closer to how
# real-world Python code is written.
#
# ============================================================================
# ALTERNATIVE APPROACH 3 — Using __str__ for pretty printing
# ============================================================================
# Adding a __str__ method lets you print a Car object directly:
#
#   def __str__(self):
#       return f"{self.model}: ${self.price:,.2f}"
#
#   car = Car("Tesla", 79999)
#   print(car)   # Output: Tesla: $79,999.00
#
# The :,.2f format adds commas as thousand separators and 2 decimal places.
#
# ============================================================================
# COMMON MISTAKES TO AVOID
# ============================================================================
# 1. Defining a @staticmethod with 'self' or 'cls' as the first parameter.
#    Static methods do NOT receive any automatic parameter. If you add
#    'self', Python will NOT pass the instance — it will just break.
#
# 2. Calling a static method on an instance (car1.list_models()) works but
#    is misleading. Call it on the class: Car.list_models().
#
# 3. Forgetting to convert price input to a number. float("79999") works,
#    but if the user types letters, it raises ValueError. In production
#    code you would wrap this in a try/except.
#
# 4. Mixing up @staticmethod and @classmethod:
#    - @staticmethod: no automatic first argument. Use when you don't need
#      access to the class or instance.
#    - @classmethod: receives 'cls'. Use when you need access to class
#      attributes and want inheritance to work properly.
#
# BEGINNER TIP:
# Try adding a method that finds the most expensive car. You can use:
#   max_price = max(Car.prices)
#   index = Car.prices.index(max_price)
#   print(f"Most expensive: {Car.models[index]} at {max_price}")
# Or, with the registry approach: max(cls.registry, key=lambda c: c.price)
