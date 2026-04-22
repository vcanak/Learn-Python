# Exercise-1: UtilityBill with Inheritance
#
# CONCEPTS COVERED:
#   - Classes and objects (OOP basics)
#   - __init__ (constructor) method
#   - Instance attributes (self.xxx)
#   - Inheritance (subclass extends a parent class)
#   - Method overriding (child redefines a parent method)
#   - super() to call the parent class constructor
#   - Polymorphism (display_bill works differently per subclass)
#
# PROBLEM SUMMARY:
#   Build a UtilityBill base class. Then create ElectricityBill (adds
#   peak surcharge) and WaterBill (applies a discount). Each subclass
#   overrides calculate_bill() with its own formula.


# ──────────────────────────────────────────────────────────────────────
# BASE CLASS
# ──────────────────────────────────────────────────────────────────────
class UtilityBill:
    """Base class representing a generic utility bill.

    Attributes:
        customer_name  (str):   Name of the customer.
        units_consumed (float): How many units were used (>= 0).
        rate_per_unit  (float): Price per single unit (>= 0).
    """

    def __init__(self, customer_name, units_consumed, rate_per_unit):
        # __init__ is the *constructor*: it runs automatically when you
        # create an object, e.g. UtilityBill("Ali", 100, 5).
        #
        # 'self' refers to the *current instance* being created.
        # Every instance attribute must be attached to self.

        self.customer_name = customer_name

        # max(0, value) ensures the attribute is never negative.
        # If someone passes -10, it becomes 0 instead.
        #
        # ALTERNATIVE APPROACH — raise an error instead of silently
        # clamping:
        #   if units_consumed < 0:
        #       raise ValueError("units_consumed cannot be negative")
        #   self.units_consumed = units_consumed
        #
        # The max() approach is simpler; the ValueError approach is
        # safer because it tells the caller they made a mistake.
        self.units_consumed = max(0, units_consumed)
        self.rate_per_unit = max(0, rate_per_unit)

    def calculate_bill(self):
        """Return the total bill: units * rate.

        This is the *base* calculation.  Subclasses will override this
        method to add surcharges or discounts — that is called
        *method overriding* and is a key part of polymorphism.
        """
        return self.units_consumed * self.rate_per_unit

    def display_bill(self):
        """Print a formatted summary of the bill.

        Notice that we call self.calculate_bill() here.  Because of
        polymorphism, if 'self' is actually an ElectricityBill, Python
        will call ElectricityBill.calculate_bill() — not this base
        version.  That is why you do NOT need to override display_bill()
        in the subclasses; it automatically picks the right calculation.
        """
        total = self.calculate_bill()

        # f-strings (formatted string literals) let you embed
        # expressions inside curly braces.
        # TIP: You can also format numbers:  f"{total:.2f}" would
        # print the total with exactly 2 decimal places.
        print(
            f"Customer: {self.customer_name}, "
            f"Units: {self.units_consumed}, "
            f"Rate: {self.rate_per_unit}, "
            f"Total: {total}"
        )

        # ALTERNATIVE APPROACH — using .format() instead of f-strings:
        #   print("Customer: {}, Units: {}, Rate: {}, Total: {}".format(
        #       self.customer_name, self.units_consumed,
        #       self.rate_per_unit, total
        #   ))


# ──────────────────────────────────────────────────────────────────────
# SUBCLASS 1 — ElectricityBill
# ──────────────────────────────────────────────────────────────────────
class ElectricityBill(UtilityBill):
    """Electricity bill adds a peak-hour surcharge on top of the base.

    Inheritance syntax:
        class ChildClass(ParentClass):
    This means ElectricityBill *inherits* every attribute and method
    from UtilityBill, and can add or override anything it needs.
    """

    def __init__(self, customer_name, units_consumed, rate_per_unit,
                 peak_surcharge_percentage):
        # super().__init__(...) calls the PARENT constructor so that
        # customer_name, units_consumed, and rate_per_unit are set up
        # exactly like a normal UtilityBill.
        #
        # COMMON MISTAKE: Forgetting super().__init__().  If you skip
        # it, self.customer_name etc. will NOT exist and you will get
        # an AttributeError later.
        super().__init__(customer_name, units_consumed, rate_per_unit)

        # This attribute is specific to ElectricityBill only.
        self.peak_surcharge_percentage = peak_surcharge_percentage

    def calculate_bill(self):
        """Override: total + surcharge.

        Formula:
            base_total     = units_consumed * rate_per_unit
            peak_surcharge = base_total * peak_surcharge_percentage / 100
            final_total    = base_total + peak_surcharge

        WHY override?  The parent calculate_bill() only knows the base
        formula.  We need a different formula that includes the
        surcharge, so we *replace* the parent method with this one.
        """
        total = self.units_consumed * self.rate_per_unit
        peak_surcharge = total * self.peak_surcharge_percentage / 100
        return total + peak_surcharge

        # ALTERNATIVE APPROACH — reuse the parent calculation:
        #   base = super().calculate_bill()   # calls UtilityBill version
        #   peak_surcharge = base * self.peak_surcharge_percentage / 100
        #   return base + peak_surcharge
        #
        # This avoids duplicating "units * rate" and is better if the
        # base formula ever changes — you only fix it in one place.


# ──────────────────────────────────────────────────────────────────────
# SUBCLASS 2 — WaterBill
# ──────────────────────────────────────────────────────────────────────
class WaterBill(UtilityBill):
    """Water bill subtracts a discount from the base total."""

    def __init__(self, customer_name, units_consumed, rate_per_unit,
                 discount_percentage):
        super().__init__(customer_name, units_consumed, rate_per_unit)
        self.discount_percentage = discount_percentage

    def calculate_bill(self):
        """Override: total - discount.

        Formula:
            base_total = units_consumed * rate_per_unit
            discount   = base_total * discount_percentage / 100
            final      = base_total - discount
        """
        total = self.units_consumed * self.rate_per_unit
        discount = total * self.discount_percentage / 100
        return total - discount

        # ALTERNATIVE APPROACH — one-liner using algebra:
        #   return (self.units_consumed * self.rate_per_unit
        #           * (1 - self.discount_percentage / 100))
        #
        # Mathematically identical, but the step-by-step version above
        # is easier to read and debug for beginners.


# ──────────────────────────────────────────────────────────────────────
# MAIN CODE — runs when you execute the script directly
# ──────────────────────────────────────────────────────────────────────

# --- Electricity Bill ---
# input() reads text from the user.  float() converts that text to a
# decimal number.  If the user types letters instead of a number,
# float() will raise a ValueError.
#
# TIP FOR BEGINNERS: You can wrap input in try/except to handle bad
# input gracefully:
#   try:
#       e_units = float(input("Units consumed: "))
#   except ValueError:
#       print("Please enter a valid number!")
print("--- Electricity Bill ---")
e_name = input("Customer name: ")
e_units = float(input("Units consumed: "))
e_rate = float(input("Rate per unit: "))
e_surcharge = float(input("Peak surcharge percentage: "))

# Create an ElectricityBill object.  Python will:
#   1. Call ElectricityBill.__init__(...)
#   2. Inside that, super().__init__(...) sets up the base attributes
#   3. Then peak_surcharge_percentage is set
electricity = ElectricityBill(e_name, e_units, e_rate, e_surcharge)

# display_bill() is inherited from UtilityBill, but it calls
# self.calculate_bill() — which resolves to ElectricityBill's version
# thanks to polymorphism.
electricity.display_bill()

# --- Water Bill ---
print("\n--- Water Bill ---")
w_name = input("Customer name: ")
w_units = float(input("Units consumed: "))
w_rate = float(input("Rate per unit: "))
w_discount = float(input("Discount percentage: "))

water = WaterBill(w_name, w_units, w_rate, w_discount)
water.display_bill()

# ──────────────────────────────────────────────────────────────────────
# KEY TAKEAWAYS FOR BEGINNERS:
#
# 1. INHERITANCE saves you from copy-pasting code.  UtilityBill holds
#    the shared logic; subclasses only add what is different.
#
# 2. super().__init__() makes sure the parent is properly initialized.
#    Always call it in your subclass __init__.
#
# 3. METHOD OVERRIDING lets each subclass customize behavior (e.g.,
#    calculate_bill) while keeping a common interface (display_bill).
#
# 4. POLYMORPHISM means the same method name (calculate_bill) does
#    different things depending on the actual object type.
#
# 5. max(0, value) is a quick way to clamp negatives, but raising a
#    ValueError is often better in real-world code.
# ──────────────────────────────────────────────────────────────────────
