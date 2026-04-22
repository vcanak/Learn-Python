"""
SOLUTION 18: The Fitness Studio Schedule

Why we need polymorphism here:
- The studio wants to place different session types in one schedule and
  call the same methods on each of them.
- Yoga, cycling, and boxing sessions share the same outside interface, but
  their goals and energy formulas are different.

Purpose of this exercise:
- Show how regular base classes and duck typing can support polymorphism
- without any abstract class machinery.

Simple analogy:
- A class schedule board lists different workouts in the same format, even
  though each workout challenges the body in a different way.

Three different approaches demonstrated.
"""

# ============================================================
# APPROACH 1: Regular inheritance with method overriding
# ============================================================
# Why this approach:
# This is the clearest introduction. The parent class gives the shared
# fields and a common session card, while child classes replace the pieces
# that vary.
# Analogy: one studio template is reused for many workouts, but each coach
# fills in a different training goal and energy level.
class WorkoutSessionV1:
    def __init__(self, title, coach_name, difficulty):
        self.title = title
        self.coach_name = coach_name
        self.difficulty = difficulty

    def warmup_message(self):
        return "Start with a light warm-up."

    def session_goal(self):
        return "General Fitness"

    def energy_points(self, duration_min):
        return float(duration_min)

    def session_card(self, duration_min):
        return (
            f"[{type(self).__name__}] {self.title} with {self.coach_name} - {self.difficulty} | "
            f"Goal: {self.session_goal()} | Energy: {self.energy_points(duration_min):.1f}"
        )


class YogaSessionV1(WorkoutSessionV1):
    def __init__(self, title, coach_name, difficulty, style):
        super().__init__(title, coach_name, difficulty)
        self.style = style

    def session_goal(self):
        return "Flexibility"

    def energy_points(self, duration_min):
        return duration_min * 1.2

    def warmup_message(self):
        return f"Begin with breathing and {self.style} mobility work."


class CyclingSessionV1(WorkoutSessionV1):
    def __init__(self, title, coach_name, difficulty, bike_count):
        super().__init__(title, coach_name, difficulty)
        self.bike_count = bike_count

    def session_goal(self):
        return "Endurance"

    def energy_points(self, duration_min):
        return duration_min * 2.0

    def warmup_message(self):
        return f"Adjust one of the {self.bike_count} bikes and start pedaling slowly."


class BoxingSessionV1(WorkoutSessionV1):
    def __init__(self, title, coach_name, difficulty, glove_required):
        super().__init__(title, coach_name, difficulty)
        self.glove_required = glove_required

    def session_goal(self):
        return "Power"

    def energy_points(self, duration_min):
        return duration_min * 2.5

    def warmup_message(self):
        if self.glove_required:
            return "Wrap your hands, wear gloves, and start light shadowboxing."
        return "Start with light shadowboxing."


def studio_schedule_report_v1(sessions, duration_min):
    print("=" * 60)
    print("STUDIO SCHEDULE REPORT")
    print("=" * 60)
    for session in sessions:
        print(session.session_card(duration_min))
        print(f"  Warm-up: {session.warmup_message()}")
        print()


# ============================================================
# APPROACH 2: Class attributes and hook methods
# ============================================================
# Why this approach:
# Once the direct version is clear, we can reduce repetition by moving some
# repeated behavior into class attributes and small helper hooks.
# Analogy: the studio software uses a standard card layout and lets each
# workout type plug in only the details that change.
class WorkoutSessionV2:
    goal_label = "General Fitness"
    energy_multiplier = 1.0

    def __init__(self, title, coach_name, difficulty):
        self.title = title
        self.coach_name = coach_name
        self.difficulty = difficulty

    def warmup_message(self):
        return "Start with a light warm-up."

    def session_goal(self):
        return self.goal_label

    def energy_points(self, duration_min):
        return duration_min * self.energy_multiplier

    def _extra_details(self):
        return ""

    def session_card(self, duration_min):
        base = (
            f"[{type(self).__name__}] {self.title} with {self.coach_name} - {self.difficulty} | "
            f"Goal: {self.session_goal()} | Energy: {self.energy_points(duration_min):.1f}"
        )
        extra = self._extra_details()
        return f"{base} | {extra}" if extra else base


class YogaSessionV2(WorkoutSessionV2):
    goal_label = "Flexibility"
    energy_multiplier = 1.2

    def __init__(self, title, coach_name, difficulty, style):
        super().__init__(title, coach_name, difficulty)
        self.style = style

    def warmup_message(self):
        return f"Ease into class with {self.style} stretches."

    def _extra_details(self):
        return f"Style: {self.style}"


class CyclingSessionV2(WorkoutSessionV2):
    goal_label = "Endurance"
    energy_multiplier = 2.0

    def __init__(self, title, coach_name, difficulty, bike_count):
        super().__init__(title, coach_name, difficulty)
        self.bike_count = bike_count

    def warmup_message(self):
        return "Check your bike setup and pedal at low resistance."

    def _extra_details(self):
        return f"Bikes: {self.bike_count}"


class BoxingSessionV2(WorkoutSessionV2):
    goal_label = "Power"
    energy_multiplier = 2.5

    def __init__(self, title, coach_name, difficulty, glove_required):
        super().__init__(title, coach_name, difficulty)
        self.glove_required = glove_required

    def warmup_message(self):
        return "Loosen shoulders and start controlled punching drills."

    def _extra_details(self):
        return f"Gloves Required: {'Yes' if self.glove_required else 'No'}"


def studio_schedule_report_v2(sessions, duration_min):
    print("=" * 60)
    print("STUDIO SCHEDULE REPORT")
    print("=" * 60)
    for session in sessions:
        print(session.session_card(duration_min))
        print(f"  Warm-up: {session.warmup_message()}")
        print()


# ============================================================
# APPROACH 3: Duck typing without inheritance
# ============================================================
# Why this approach:
# Different objects can still be polymorphic if they simply expose the same
# method names. No shared parent is required.
# Analogy: three guest coaches use different training systems, but the
# schedule board can still work with all of them because they all send the
# same kind of session information.
class YogaSessionV3:
    def __init__(self, title, coach_name, difficulty, style):
        self.title = title
        self.coach_name = coach_name
        self.difficulty = difficulty
        self.style = style

    def warmup_message(self):
        return f"Open with calm {self.style} breathing."

    def session_goal(self):
        return "Flexibility"

    def energy_points(self, duration_min):
        return duration_min * 1.2

    def session_card(self, duration_min):
        return (
            f"[YogaSession] {self.title} with {self.coach_name} - {self.difficulty} | "
            f"Goal: {self.session_goal()} | Energy: {self.energy_points(duration_min):.1f}"
        )


class CyclingSessionV3:
    def __init__(self, title, coach_name, difficulty, bike_count):
        self.title = title
        self.coach_name = coach_name
        self.difficulty = difficulty
        self.bike_count = bike_count

    def warmup_message(self):
        return f"Pick one of the {self.bike_count} bikes and build rhythm slowly."

    def session_goal(self):
        return "Endurance"

    def energy_points(self, duration_min):
        return duration_min * 2.0

    def session_card(self, duration_min):
        return (
            f"[CyclingSession] {self.title} with {self.coach_name} - {self.difficulty} | "
            f"Goal: {self.session_goal()} | Energy: {self.energy_points(duration_min):.1f}"
        )


class BoxingSessionV3:
    def __init__(self, title, coach_name, difficulty, glove_required):
        self.title = title
        self.coach_name = coach_name
        self.difficulty = difficulty
        self.glove_required = glove_required

    def warmup_message(self):
        return "Start footwork drills before heavy combinations."

    def session_goal(self):
        return "Power"

    def energy_points(self, duration_min):
        return duration_min * 2.5

    def session_card(self, duration_min):
        return (
            f"[BoxingSession] {self.title} with {self.coach_name} - {self.difficulty} | "
            f"Goal: {self.session_goal()} | Energy: {self.energy_points(duration_min):.1f}"
        )


def studio_schedule_report_v3(sessions, duration_min):
    print("=" * 60)
    print("STUDIO SCHEDULE REPORT")
    print("=" * 60)
    for session in sessions:
        print(session.session_card(duration_min))
        print(f"  Warm-up: {session.warmup_message()}")
        print()


# ============================================================
# TEST
# ============================================================
if __name__ == "__main__":
    print("=== Approach 1: Regular Inheritance ===")
    s1 = YogaSessionV1("Morning Flow", "Dila", "Medium", "Vinyasa")
    s2 = CyclingSessionV1("Cardio Blast", "Emre", "Hard", 18)
    s3 = BoxingSessionV1("Punch Lab", "Seda", "Hard", True)
    studio_schedule_report_v1([s1, s2, s3], 45)
    print(s1.energy_points(45))
    print(s3.session_goal())

    print("\n=== Approach 2: Class Attributes + Hooks ===")
    s4 = YogaSessionV2("Sunrise Stretch", "Aylin", "Easy", "Hatha")
    s5 = CyclingSessionV2("Hill Sprint", "Can", "Hard", 20)
    s6 = BoxingSessionV2("Core Strikes", "Burak", "Medium", True)
    studio_schedule_report_v2([s4, s5, s6], 40)

    print("\n=== Approach 3: Duck Typing ===")
    s7 = YogaSessionV3("Balance Flow", "Mina", "Medium", "Power Yoga")
    s8 = CyclingSessionV3("Road Rhythm", "Kaan", "Medium", 16)
    s9 = BoxingSessionV3("Quick Hands", "Ece", "Hard", False)
    studio_schedule_report_v3([s7, s8, s9], 35)
