"""
QUESTION 18: The Fitness Studio Schedule

At a busy fitness studio, the manager, Burcu, organizes yoga, cycling, and
boxing sessions. Every session has a coach and a difficulty level, but each
session type calculates energy points differently and describes its goal in
its own way.

She wants to keep different session objects in one schedule list and use the
same method calls on all of them without writing special-case checks.

Here's what Burcu needs:

- A base WorkoutSession class with:
    - title
    - coach_name
    - difficulty
- All sessions should have:
    - session_goal() -> returns the main goal of the session
    - energy_points(duration_min) -> returns the energy points earned
- The base WorkoutSession should have:
    - warmup_message() -> returns:
      "Start with a light warm-up."
    - session_card(duration_min) -> returns:
      "[YogaSession] Morning Flow with Dila - Medium | Goal: Flexibility | Energy: 54.0"
- A YogaSession subclass with an extra style attribute.
  Its goal should be "Flexibility"
  Its energy points should be duration_min * 1.2
- A CyclingSession subclass with an extra bike_count attribute.
  Its goal should be "Endurance"
  Its energy points should be duration_min * 2.0
- A BoxingSession subclass with an extra glove_required attribute.
  Its goal should be "Power"
  Its energy points should be duration_min * 2.5
- Write a function studio_schedule_report(sessions, duration_min) that takes
  a mixed list of sessions and prints each session card and warmup message.

Create the base class and the three subclasses.
Do NOT use abstract classes. Use regular inheritance and polymorphism.

Test with:
    s1 = YogaSession("Morning Flow", "Dila", "Medium", "Vinyasa")
    s2 = CyclingSession("Cardio Blast", "Emre", "Hard", 18)
    s3 = BoxingSession("Punch Lab", "Seda", "Hard", True)

    studio_schedule_report([s1, s2, s3], 45)
    print(s1.energy_points(45))
    print(s3.session_goal())

OOP Concepts: Inheritance, method overriding, polymorphism, regular base classes
"""
