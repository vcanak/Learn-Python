# Exercise-3: GymMember with Inheritance
#
# CONCEPTS COVERED:
#   - Classes, __init__, instance attributes
#   - Class attributes (shared across ALL instances)
#   - @classmethod — method that receives the CLASS, not an instance
#   - @staticmethod — method that belongs to the class but does NOT
#     receive self or cls; it is just a regular function namespaced
#     inside the class
#   - Inheritance, super(), method overriding
#   - BMI (Body Mass Index) calculation
#
# PROBLEM SUMMARY:
#   GymMember tracks name, weight, height, and a running count of all
#   members via a class attribute.  PersonalTrainer adds clients_count.
#   Athlete adds sport.  A static method classifies BMI into categories.


# ──────────────────────────────────────────────────────────────────────
# BASE CLASS
# ──────────────────────────────────────────────────────────────────────
class GymMember:
    """A gym member with BMI tracking.

    Class attribute:
        total_members (int): Number of GymMember objects ever created.
            Shared across ALL instances and subclasses.

    Instance attributes:
        name      (str):   Member's name.
        weight_kg (float): Weight in kilograms (> 0).
        height_m  (float): Height in meters (> 0).
    """

    # CLASS ATTRIBUTE — belongs to the class itself, not to any single
    # object.  Every instance (including subclass instances) shares
    # the same counter.
    #
    # WHY use a class attribute?  Because the total number of members
    # is not specific to one person — it is information about the
    # *entire group*.
    #
    # COMMON MISTAKE: Writing self.total_members += 1 in __init__
    # instead of GymMember.total_members += 1.  Using 'self' would
    # create a NEW instance attribute that shadows the class one,
    # breaking the shared counter.
    total_members = 0

    def __init__(self, name, weight_kg, height_m):
        self.name = name

        # max(0.01, value) ensures weight and height are at least 0.01.
        # WHY 0.01 and not 0?  Because height appears in a division
        # (BMI = weight / height^2).  If height were 0, we would get a
        # ZeroDivisionError.
        #
        # ALTERNATIVE APPROACH — raise an error:
        #   if weight_kg <= 0:
        #       raise ValueError("weight_kg must be positive")
        #   if height_m <= 0:
        #       raise ValueError("height_m must be positive")
        self.weight_kg = max(0.01, weight_kg)
        self.height_m = max(0.01, height_m)

        # Increment the CLASS-level counter.
        # Always use ClassName.attribute (not self.attribute) when you
        # want to modify a class attribute.
        GymMember.total_members += 1

    def bmi(self):
        """Calculate Body Mass Index.

        Formula:  BMI = weight_kg / (height_m ** 2)

        The ** operator is Python's exponentiation (power) operator.
        height_m ** 2 means "height squared".

        Returns:
            float: The BMI value.
        """
        return self.weight_kg / (self.height_m ** 2)

        # ALTERNATIVE APPROACH — using pow():
        #   return self.weight_kg / pow(self.height_m, 2)

    def display_member(self):
        """Print member info including BMI rounded to 2 decimals.

        The :.2f format specifier inside the f-string rounds the float
        to 2 decimal places for cleaner output.
        """
        print(
            f"Member: {self.name}, "
            f"Weight: {self.weight_kg} kg, "
            f"Height: {self.height_m} m, "
            f"BMI: {self.bmi():.2f}"
        )

    # ── CLASS METHOD ─────────────────────────────────────────────────
    @classmethod
    def member_count(cls):
        """Return the total number of GymMember objects created.

        @classmethod makes Python pass the CLASS (not an instance) as
        the first argument.  By convention we call it 'cls'.

        WHY a classmethod?
        - It accesses a CLASS attribute (total_members).
        - You can call it without creating an object:
              GymMember.member_count()
        - You can also call it on an instance:
              member1.member_count()   (works but less common)

        DIFFERENCE from @staticmethod:
        - @classmethod receives 'cls' and can access class attributes.
        - @staticmethod receives nothing — it is a plain function.
        """
        return cls.total_members

    # ── STATIC METHOD ────────────────────────────────────────────────
    @staticmethod
    def bmi_category(bmi):
        """Classify a BMI value into a health category.

        @staticmethod means this method does NOT receive 'self' or
        'cls'.  It is essentially a regular function that lives inside
        the class for organizational purposes.

        WHY a staticmethod?
        - It does not need any instance data (no self).
        - It does not need any class data (no cls).
        - It is logically related to GymMember, so we keep it here
          rather than making it a standalone function.

        Args:
            bmi (float): The BMI value to classify.

        Returns:
            str: One of "Underweight", "Normal", "Overweight", "Obese".
        """
        if bmi < 18.5:
            return "Underweight"
        elif bmi < 25:
            return "Normal"
        elif bmi < 30:
            return "Overweight"
        else:
            return "Obese"

        # ALTERNATIVE APPROACH — dictionary with thresholds:
        #   categories = [
        #       (18.5, "Underweight"),
        #       (25,   "Normal"),
        #       (30,   "Overweight"),
        #   ]
        #   for threshold, label in categories:
        #       if bmi < threshold:
        #           return label
        #   return "Obese"
        #
        # This approach is more scalable if you have many categories,
        # but the if/elif chain is simpler and perfectly fine here.


# ──────────────────────────────────────────────────────────────────────
# SUBCLASS 1 — PersonalTrainer
# ──────────────────────────────────────────────────────────────────────
class PersonalTrainer(GymMember):
    """A gym member who is also a personal trainer.

    Additional attribute:
        clients_count (int): Number of clients this trainer has.

    Overrides display_member() to also show the client count.
    """

    def __init__(self, name, weight_kg, height_m, clients_count):
        # super().__init__ sets name, weight_kg, height_m AND
        # increments total_members.
        super().__init__(name, weight_kg, height_m)
        self.clients_count = clients_count

    def display_member(self):
        """Print base member info, then add the clients count.

        super().display_member() calls GymMember.display_member(),
        which prints the name/weight/height/BMI line.  Then we add
        one more line for clients.

        WHY call super()?  To avoid copy-pasting the print statement
        from GymMember.  If the base display ever changes, this
        subclass automatically picks up the update.
        """
        super().display_member()
        print(f"Clients: {self.clients_count}")


# ──────────────────────────────────────────────────────────────────────
# SUBCLASS 2 — Athlete
# ──────────────────────────────────────────────────────────────────────
class Athlete(GymMember):
    """A gym member who is a competitive athlete.

    Additional attribute:
        sport (str): The sport this athlete competes in.

    Overrides display_member() to also show the sport.
    """

    def __init__(self, name, weight_kg, height_m, sport):
        super().__init__(name, weight_kg, height_m)
        self.sport = sport

    def display_member(self):
        """Print base member info, then add the sport."""
        super().display_member()
        print(f"Sport: {self.sport}")


# ──────────────────────────────────────────────────────────────────────
# MAIN CODE
# ──────────────────────────────────────────────────────────────────────

# Create one of each type.  Each creation increments total_members.
# After these three lines, GymMember.total_members == 3.
member1 = GymMember("Ali", 75, 1.80)
trainer1 = PersonalTrainer("Ayse", 65, 1.70, 10)
athlete1 = Athlete("Mehmet", 85, 1.85, "Basketball")

# Loop through all three objects.
# Because they all inherit from GymMember, they all have .bmi() and
# .display_member().  But display_member() behaves differently for
# PersonalTrainer and Athlete — that is POLYMORPHISM.
#
# ALTERNATIVE APPROACH — without a loop:
#   member1.display_member()
#   print(f"BMI Category: {GymMember.bmi_category(member1.bmi())}")
#   trainer1.display_member()
#   ... (repeated for each person)
#
# The loop approach is cleaner and avoids repetition.
for person in [member1, trainer1, athlete1]:
    person.display_member()

    # Calculate BMI and then classify it using the static method.
    bmi_val = person.bmi()
    print(f"BMI Category: {GymMember.bmi_category(bmi_val)}")

    # Empty print() adds a blank line for readability.
    print()

# Call the class method to see how many members were created.
# This works because every __init__ call (including from subclasses)
# increments GymMember.total_members.
print(f"Total members: {GymMember.member_count()}")

# ──────────────────────────────────────────────────────────────────────
# KEY TAKEAWAYS FOR BEGINNERS:
#
# 1. CLASS ATTRIBUTE (total_members) is shared by all instances.
#    Modify it via ClassName.attribute, not self.attribute.
#
# 2. @classmethod receives 'cls' (the class) — useful for accessing
#    class-level data like total_members.
#
# 3. @staticmethod receives neither 'self' nor 'cls' — it is a plain
#    helper function that logically belongs to the class.
#
# 4. super().display_member() lets subclasses EXTEND (not replace)
#    the parent's display by adding extra lines after the base output.
#
# 5. POLYMORPHISM: The for-loop calls person.display_member() and
#    Python automatically picks the right version based on the
#    object's actual type.
#
# 6. Avoiding ZeroDivisionError: max(0.01, height_m) ensures height
#    is never zero before dividing in the BMI formula.
# ──────────────────────────────────────────────────────────────────────
