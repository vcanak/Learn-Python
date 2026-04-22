"""
SOLUTION 19: The School Talent Show

Why we need polymorphism here:
- The lineup function should work with many act types through the same
  method names.
- Acts can be very different internally while still looking consistent to
  the scheduling code.

Purpose of this exercise:
- Show that polymorphism can come from regular inheritance or pure duck
  typing, not only from abstract classes.

Simple analogy:
- A stage manager asks every performer the same three questions: "Who are
  you?", "What will you do?", and "How long will it take?"

Three different approaches demonstrated.
"""

# ============================================================
# APPROACH 1: Regular inheritance with shared behavior
# ============================================================
# Why this approach:
# This version uses a normal base class to hold common formatting, then lets
# each act customize its own performance style.
# Analogy: one backstage form is reused for every act, but the actual show
# description changes from performer to performer.
class PerformanceActV1:
    def __init__(self, performer_name, act_title, minutes):
        self.performer_name = performer_name
        self.act_title = act_title
        self.minutes = minutes

    def title_card(self):
        return f"[{type(self).__name__}] {self.performer_name} - {self.act_title}"

    def perform(self):
        return f"{self.performer_name} is now performing."

    def duration_min(self):
        return self.minutes


class SpeechActV1(PerformanceActV1):
    def __init__(self, speaker_name, topic, minutes):
        super().__init__(speaker_name, topic, minutes)

    def perform(self):
        return f"{self.performer_name} is giving a speech about {self.act_title}."


class SongActV1(PerformanceActV1):
    def __init__(self, band_name, song_title, minutes, instrument_count):
        super().__init__(band_name, song_title, minutes)
        self.instrument_count = instrument_count

    def perform(self):
        return (
            f"{self.performer_name} is playing '{self.act_title}' "
            f"with {self.instrument_count} instruments."
        )


class MagicActV1(PerformanceActV1):
    def __init__(self, magician_name, trick_name, minutes, uses_assistant):
        super().__init__(magician_name, trick_name, minutes)
        self.uses_assistant = uses_assistant

    def perform(self):
        if self.uses_assistant:
            return f"{self.performer_name} is performing '{self.act_title}' with an assistant."
        return f"{self.performer_name} is performing '{self.act_title}' solo."


def talent_show_lineup_v1(acts):
    print("=" * 60)
    print("TALENT SHOW LINEUP")
    print("=" * 60)
    total_time = 0
    for act in acts:
        print(act.title_card())
        print(f"  Performance: {act.perform()}")
        print(f"  Duration: {act.duration_min()} min")
        total_time += act.duration_min()
        print()
    print(f"Total show time: {total_time} min")


# ============================================================
# APPROACH 2: Base class with helper labels
# ============================================================
# Why this approach:
# Once the main idea is clear, we can make the formatting more deliberate by
# separating the label from the act-specific message.
# Analogy: the stage program uses one print template, while each act adds
# its own custom description underneath.
class PerformanceActV2:
    act_label = "PerformanceAct"

    def __init__(self, performer_name, act_title, minutes):
        self.performer_name = performer_name
        self.act_title = act_title
        self.minutes = minutes

    def title_card(self):
        return f"[{self.act_label}] {self.performer_name} - {self.act_title}"

    def perform(self):
        return f"{self.performer_name} is ready."

    def duration_min(self):
        return self.minutes


class SpeechActV2(PerformanceActV2):
    act_label = "SpeechAct"

    def __init__(self, speaker_name, topic, minutes):
        super().__init__(speaker_name, topic, minutes)

    def perform(self):
        return f"{self.performer_name} is sharing ideas on {self.act_title}."


class SongActV2(PerformanceActV2):
    act_label = "SongAct"

    def __init__(self, band_name, song_title, minutes, instrument_count):
        super().__init__(band_name, song_title, minutes)
        self.instrument_count = instrument_count

    def perform(self):
        return f"{self.performer_name} starts '{self.act_title}' with {self.instrument_count} instruments."


class MagicActV2(PerformanceActV2):
    act_label = "MagicAct"

    def __init__(self, magician_name, trick_name, minutes, uses_assistant):
        super().__init__(magician_name, trick_name, minutes)
        self.uses_assistant = uses_assistant

    def perform(self):
        assistant_text = "with an assistant" if self.uses_assistant else "without an assistant"
        return f"{self.performer_name} reveals '{self.act_title}' {assistant_text}."


def talent_show_lineup_v2(acts):
    print("=" * 60)
    print("TALENT SHOW LINEUP")
    print("=" * 60)
    total_time = 0
    for act in acts:
        print(act.title_card())
        print(f"  Performance: {act.perform()}")
        print(f"  Duration: {act.duration_min()} min")
        total_time += act.duration_min()
        print()
    print(f"Total show time: {total_time} min")


# ============================================================
# APPROACH 3: Pure duck typing with no shared parent
# ============================================================
# Why this approach:
# This version makes the point directly: polymorphism only needs a shared
# interface, not a shared inheritance tree.
# Analogy: the stage manager does not care where each performer trained, as
# long as each one can provide the same lineup information.
class SpeechActV3:
    def __init__(self, speaker_name, topic, minutes):
        self.speaker_name = speaker_name
        self.topic = topic
        self.minutes = minutes

    def title_card(self):
        return f"[SpeechAct] {self.speaker_name} - {self.topic}"

    def perform(self):
        return f"{self.speaker_name} is giving a speech about {self.topic}."

    def duration_min(self):
        return self.minutes


class SongActV3:
    def __init__(self, band_name, song_title, minutes, instrument_count):
        self.band_name = band_name
        self.song_title = song_title
        self.minutes = minutes
        self.instrument_count = instrument_count

    def title_card(self):
        return f"[SongAct] {self.band_name} - {self.song_title}"

    def perform(self):
        return f"{self.band_name} performs '{self.song_title}' with {self.instrument_count} instruments."

    def duration_min(self):
        return self.minutes


class MagicActV3:
    def __init__(self, magician_name, trick_name, minutes, uses_assistant):
        self.magician_name = magician_name
        self.trick_name = trick_name
        self.minutes = minutes
        self.uses_assistant = uses_assistant

    def title_card(self):
        return f"[MagicAct] {self.magician_name} - {self.trick_name}"

    def perform(self):
        if self.uses_assistant:
            return f"{self.magician_name} presents '{self.trick_name}' with an assistant."
        return f"{self.magician_name} presents '{self.trick_name}' alone."

    def duration_min(self):
        return self.minutes


def talent_show_lineup_v3(acts):
    print("=" * 60)
    print("TALENT SHOW LINEUP")
    print("=" * 60)
    total_time = 0
    for act in acts:
        print(act.title_card())
        print(f"  Performance: {act.perform()}")
        print(f"  Duration: {act.duration_min()} min")
        total_time += act.duration_min()
        print()
    print(f"Total show time: {total_time} min")


# ============================================================
# TEST
# ============================================================
if __name__ == "__main__":
    print("=== Approach 1: Regular Inheritance ===")
    a1 = SpeechActV1("Elif", "Climate Awareness", 4)
    a2 = SongActV1("The Sparks", "Dream Again", 5, 4)
    a3 = MagicActV1("Mert", "Floating Ring", 6, True)
    talent_show_lineup_v1([a1, a2, a3])
    print(a2.perform())
    print(a3.duration_min())

    print("\n=== Approach 2: Helper Labels ===")
    a4 = SpeechActV2("Sena", "Healthy Habits", 3)
    a5 = SongActV2("Blue Echo", "Night Walk", 4, 3)
    a6 = MagicActV2("Aras", "Vanishing Coin", 5, False)
    talent_show_lineup_v2([a4, a5, a6])

    print("\n=== Approach 3: Duck Typing ===")
    a7 = SpeechActV3("Cem", "Teamwork", 4)
    a8 = SongActV3("Sunset Crew", "Higher", 5, 5)
    a9 = MagicActV3("Lina", "Invisible Rope", 6, True)
    talent_show_lineup_v3([a7, a8, a9])
