# Exercise-2: PhysicsObject with Inheritance
#
# CONCEPTS COVERED:
#   - Classes, __init__, instance attributes
#   - Inheritance and super()
#   - Method overriding (calculate_force in each subclass)
#   - Newton's Second Law: F = m * a
#   - Real-world modeling with OOP
#
# PROBLEM SUMMARY:
#   Model physics objects.  A base PhysicsObject uses F = m * a.
#   Vehicle adds friction force.  Elevator adds passenger weight.


# ──────────────────────────────────────────────────────────────────────
# BASE CLASS
# ──────────────────────────────────────────────────────────────────────
class PhysicsObject:
    """A generic physics object with mass and acceleration.

    Uses Newton's Second Law:  F = m * a

    Attributes:
        mass         (float): Mass in kilograms (>= 0).
        acceleration (float): Acceleration in m/s^2 (>= 0).
    """

    def __init__(self, mass, acceleration):
        # max(0, value) clamps negative inputs to zero.
        # WHY: Negative mass or acceleration does not make physical
        # sense in this simplified model.
        #
        # ALTERNATIVE APPROACH — use abs() to keep the magnitude:
        #   self.mass = abs(mass)
        #
        # ALTERNATIVE APPROACH — raise an error:
        #   if mass < 0:
        #       raise ValueError("Mass cannot be negative")
        self.mass = max(0, mass)
        self.acceleration = max(0, acceleration)

    def calculate_force(self):
        """Return force using F = m * a (Newton's Second Law).

        Subclasses will override this to add extra forces like
        friction or passenger weight.
        """
        return self.mass * self.acceleration

    def display_object(self):
        """Print mass, acceleration, and the calculated force.

        Just like in Exercise-1, this method calls
        self.calculate_force().  Thanks to polymorphism, if 'self' is
        a Vehicle, Python automatically calls Vehicle.calculate_force()
        — so display_object() does NOT need to be overridden.
        """
        force = self.calculate_force()
        print(
            f"Mass: {self.mass} kg, "
            f"Acceleration: {self.acceleration} m/s^2, "
            f"Force: {force} N"
        )

        # TIP: To show force with 2 decimal places, use f"{force:.2f}"


# ──────────────────────────────────────────────────────────────────────
# SUBCLASS 1 — Vehicle
# ──────────────────────────────────────────────────────────────────────
class Vehicle(PhysicsObject):
    """A vehicle that experiences friction in addition to F = m * a.

    Friction force = mass * friction_coefficient
    Total force    = m * a + friction

    In real physics, friction_coefficient (mu) is usually between
    0 and 1, but the code does not enforce that.
    """

    def __init__(self, mass, acceleration, friction_coefficient):
        # Let the parent set up mass and acceleration (with clamping).
        super().__init__(mass, acceleration)

        # friction_coefficient is specific to Vehicle only.
        # COMMON MISTAKE: Writing self.friction = friction_coefficient
        # and then using self.friction_coefficient later (or vice versa).
        # Always make sure the name you *set* matches the name you *use*.
        self.friction_coefficient = friction_coefficient

    def calculate_force(self):
        """Override: F = m * a + friction.

        Step by step:
            1. friction = mass * friction_coefficient
            2. force    = mass * acceleration + friction
        """
        friction = self.mass * self.friction_coefficient
        return self.mass * self.acceleration + friction

        # ALTERNATIVE APPROACH — reuse parent's calculation:
        #   base_force = super().calculate_force()  # m * a
        #   friction = self.mass * self.friction_coefficient
        #   return base_force + friction
        #
        # This is cleaner because if the base formula ever changes,
        # you only update it in one place (PhysicsObject).

        # ALTERNATIVE APPROACH — factor out mass:
        #   return self.mass * (self.acceleration
        #                       + self.friction_coefficient)
        #
        # Mathematically the same, but the explicit version is easier
        # for beginners to map back to the physics equations.


# ──────────────────────────────────────────────────────────────────────
# SUBCLASS 2 — Elevator
# ──────────────────────────────────────────────────────────────────────
class Elevator(PhysicsObject):
    """An elevator carrying passengers.

    Total force = (mass + passengers_weight) * acceleration

    The elevator must accelerate both its own mass AND the passengers.
    """

    def __init__(self, mass, acceleration, passengers_weight):
        super().__init__(mass, acceleration)

        # passengers_weight is in kilograms.
        self.passengers_weight = passengers_weight

    def calculate_force(self):
        """Override: F = m * a + passengers_weight * a.

        This is equivalent to (m + passengers_weight) * a, meaning
        the total weight being accelerated includes the passengers.
        """
        return (self.mass * self.acceleration
                + self.passengers_weight * self.acceleration)

        # ALTERNATIVE APPROACH — factor out acceleration:
        #   return (self.mass + self.passengers_weight) * self.acceleration
        #
        # Both are mathematically identical.  The factored version is
        # more intuitive: "total mass times acceleration".

        # ALTERNATIVE APPROACH — reuse parent:
        #   base = super().calculate_force()  # m * a
        #   return base + self.passengers_weight * self.acceleration


# ──────────────────────────────────────────────────────────────────────
# MAIN CODE
# ──────────────────────────────────────────────────────────────────────

# --- Vehicle ---
# float(input(...)) reads a string from the user and converts it to a
# floating-point number.
#
# TIP: If you want to handle invalid input, wrap in try/except:
#   try:
#       v_mass = float(input("Mass: "))
#   except ValueError:
#       print("Invalid number!")
print("--- Vehicle ---")
v_mass = float(input("Mass: "))
v_acc = float(input("Acceleration: "))
v_friction = float(input("Friction coefficient: "))

# Create a Vehicle object.  Python calls:
#   Vehicle.__init__  ->  super().__init__  (sets mass & acceleration)
#                     ->  sets friction_coefficient
vehicle = Vehicle(v_mass, v_acc, v_friction)

# display_object() is inherited from PhysicsObject.
# It calls self.calculate_force(), which resolves to
# Vehicle.calculate_force() — polymorphism in action!
vehicle.display_object()

# --- Elevator ---
print("\n--- Elevator ---")
e_mass = float(input("Mass: "))
e_acc = float(input("Acceleration: "))
e_pw = float(input("Passengers weight: "))

elevator = Elevator(e_mass, e_acc, e_pw)
elevator.display_object()

# ──────────────────────────────────────────────────────────────────────
# KEY TAKEAWAYS FOR BEGINNERS:
#
# 1. INHERITANCE: Vehicle and Elevator share display_object() from
#    PhysicsObject without rewriting it.
#
# 2. METHOD OVERRIDING: Each subclass provides its own
#    calculate_force() to include extra forces (friction, passengers).
#
# 3. super().__init__() sets up the shared attributes (mass,
#    acceleration).  The subclass __init__ then adds its own extras.
#
# 4. REUSING THE PARENT METHOD via super().calculate_force() is a
#    good habit — it avoids duplicating the base formula.
#
# 5. NAMING MATTERS: Keep attribute names consistent between where
#    you assign them and where you read them.
# ──────────────────────────────────────────────────────────────────────
