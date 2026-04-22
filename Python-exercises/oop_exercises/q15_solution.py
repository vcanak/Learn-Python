"""
SOLUTION 15: The Bootcamp Learning Path

Why we need abstract classes here:
- Videos, articles, and live sessions all belong to the same learning
  system, but they calculate time and engagement differently.
- An abstract parent lets us define the common contract once and force
  every content type to supply its own behavior.

Purpose of this exercise:
- Show how abstract methods and abstract properties support clean
  polymorphic reporting across multiple content formats.

Simple analogy:
- A school schedule can list lessons in different formats, but the planner
  still expects each lesson to answer the same basic questions.

Three different approaches demonstrated.
"""
from abc import ABC, abstractmethod


# ============================================================
# APPROACH 1: ABC with abstract property and direct formulas
# ============================================================
# Why this approach:
# This version is the clearest introduction to abstract properties and
# polymorphic methods. Each subclass directly states its type and formulas.
# Analogy: a planner asks every lesson card, "What type are you?" and
# "How long will you take?" and each card answers in its own way.
class LearningContentV1(ABC):
    def __init__(self, title, topic):
        self.title = title
        self.topic = topic

    @property
    @abstractmethod
    def content_type(self):
        pass

    @abstractmethod
    def study_time(self):
        pass

    @abstractmethod
    def engagement_points(self):
        pass

    def summary(self):
        return f"[{self.content_type}] {self.title} - {self.topic}"

    def study_card(self):
        return (
            f"{self.summary()} | Study Time: {self.study_time()} min | "
            f"Engagement: {self.engagement_points():.1f} pts"
        )


class VideoLessonV1(LearningContentV1):
    def __init__(self, title, topic, duration_min, resolution):
        super().__init__(title, topic)
        self.duration_min = duration_min
        self.resolution = resolution

    @property
    def content_type(self):
        return "VideoLesson"

    def study_time(self):
        return self.duration_min

    def engagement_points(self):
        return self.duration_min * 2


class ArticleLessonV1(LearningContentV1):
    def __init__(self, title, topic, word_count):
        super().__init__(title, topic)
        self.word_count = word_count

    @property
    def content_type(self):
        return "ArticleLesson"

    def study_time(self):
        return max(1, (self.word_count + 199) // 200)

    def engagement_points(self):
        return self.study_time() * 1.5


class LiveSessionV1(LearningContentV1):
    def __init__(self, title, topic, duration_min, speaker_name):
        super().__init__(title, topic)
        self.duration_min = duration_min
        self.speaker_name = speaker_name

    @property
    def content_type(self):
        return "LiveSession"

    def study_time(self):
        return self.duration_min

    def engagement_points(self):
        return self.duration_min * 3


def learning_path_report_v1(contents):
    print("=" * 60)
    print("LEARNING PATH REPORT")
    print("=" * 60)
    total_points = 0
    for content in contents:
        print(content.study_card())
        total_points += content.engagement_points()
    print("-" * 60)
    print(f"Total engagement points: {total_points:.1f}")


# ============================================================
# APPROACH 2: ABC with validation and extra detail hooks
# ============================================================
# Why this approach:
# After learning the basic contract, we can make the parent class more
# helpful by adding validation and a place for each subclass to expose its
# special details.
# Analogy: the school planner now checks lesson values first, then lets each
# lesson add one extra note to its study card.
class LearningContentV2(ABC):
    def __init__(self, title, topic):
        self.title = title
        self.topic = topic

    def _ensure_positive(self, value, field_name):
        if value <= 0:
            raise ValueError(f"{field_name} must be positive.")

    @property
    @abstractmethod
    def content_type(self):
        pass

    @abstractmethod
    def study_time(self):
        pass

    @abstractmethod
    def engagement_points(self):
        pass

    def _extra_details(self):
        return ""

    def summary(self):
        base = f"[{self.content_type}] {self.title} - {self.topic}"
        extra = self._extra_details()
        return f"{base} - {extra}" if extra else base

    def study_card(self):
        return (
            f"{self.summary()} | Study Time: {self.study_time()} min | "
            f"Engagement: {self.engagement_points():.1f} pts"
        )


class VideoLessonV2(LearningContentV2):
    def __init__(self, title, topic, duration_min, resolution):
        super().__init__(title, topic)
        self._ensure_positive(duration_min, "Duration")
        self.duration_min = duration_min
        self.resolution = resolution

    @property
    def content_type(self):
        return "VideoLesson"

    def study_time(self):
        return self.duration_min

    def engagement_points(self):
        return self.duration_min * 2

    def _extra_details(self):
        return f"Resolution: {self.resolution}"


class ArticleLessonV2(LearningContentV2):
    def __init__(self, title, topic, word_count):
        super().__init__(title, topic)
        self._ensure_positive(word_count, "Word count")
        self.word_count = word_count

    @property
    def content_type(self):
        return "ArticleLesson"

    def study_time(self):
        return max(1, (self.word_count + 199) // 200)

    def engagement_points(self):
        return self.study_time() * 1.5

    def _extra_details(self):
        return f"Words: {self.word_count}"


class LiveSessionV2(LearningContentV2):
    def __init__(self, title, topic, duration_min, speaker_name):
        super().__init__(title, topic)
        self._ensure_positive(duration_min, "Duration")
        self.duration_min = duration_min
        self.speaker_name = speaker_name

    @property
    def content_type(self):
        return "LiveSession"

    def study_time(self):
        return self.duration_min

    def engagement_points(self):
        return self.duration_min * 3

    def _extra_details(self):
        return f"Speaker: {self.speaker_name}"


def learning_path_report_v2(contents):
    print("=" * 60)
    print("LEARNING PATH REPORT")
    print("=" * 60)
    total_points = 0
    for content in contents:
        print(content.study_card())
        total_points += content.engagement_points()
    print("-" * 60)
    print(f"Total engagement points: {total_points:.1f}")


# ============================================================
# APPROACH 3: Abstract parent + intermediate timed-content class
# ============================================================
# Why this approach:
# Some content types already share more than just the abstract contract.
# Videos and live sessions are both time-based, so we let them inherit a
# shared implementation for study_time().
# Analogy: two lesson formats use the same classroom clock, while the
# article uses a reading-speed rule instead.
class LearningContentV3(ABC):
    def __init__(self, title, topic):
        self.title = title
        self.topic = topic

    @property
    @abstractmethod
    def content_type(self):
        pass

    @abstractmethod
    def study_time(self):
        pass

    @abstractmethod
    def engagement_points(self):
        pass

    def summary(self):
        return f"[{self.content_type}] {self.title} - {self.topic}"

    def study_card(self):
        return (
            f"{self.summary()} | Study Time: {self.study_time()} min | "
            f"Engagement: {self.engagement_points():.1f} pts"
        )


class TimedContentV3(LearningContentV3, ABC):
    def __init__(self, title, topic, duration_min):
        super().__init__(title, topic)
        self.duration_min = duration_min

    def study_time(self):
        return self.duration_min


class VideoLessonV3(TimedContentV3):
    def __init__(self, title, topic, duration_min, resolution):
        super().__init__(title, topic, duration_min)
        self.resolution = resolution

    @property
    def content_type(self):
        return "VideoLesson"

    def engagement_points(self):
        return self.duration_min * 2


class LiveSessionV3(TimedContentV3):
    def __init__(self, title, topic, duration_min, speaker_name):
        super().__init__(title, topic, duration_min)
        self.speaker_name = speaker_name

    @property
    def content_type(self):
        return "LiveSession"

    def engagement_points(self):
        return self.duration_min * 3


class ArticleLessonV3(LearningContentV3):
    def __init__(self, title, topic, word_count):
        super().__init__(title, topic)
        self.word_count = word_count

    @property
    def content_type(self):
        return "ArticleLesson"

    def study_time(self):
        return max(1, (self.word_count + 199) // 200)

    def engagement_points(self):
        return self.study_time() * 1.5


def learning_path_report_v3(contents):
    print("=" * 60)
    print("LEARNING PATH REPORT")
    print("=" * 60)
    total_points = 0
    for content in contents:
        print(content.study_card())
        total_points += content.engagement_points()
    print("-" * 60)
    print(f"Total engagement points: {total_points:.1f}")


# ============================================================
# TEST
# ============================================================
if __name__ == "__main__":
    print("=== Approach 1: Abstract Property + Direct Formulas ===")
    c1 = VideoLessonV1("Polymorphism Basics", "OOP", 25, "1080p")
    c2 = ArticleLessonV1("Why Abstract Classes Matter", "OOP", 850)
    c3 = LiveSessionV1("Design Patterns Q&A", "Advanced OOP", 40, "Dr. Eren")
    learning_path_report_v1([c1, c2, c3])
    print(c2.content_type)
    print(c3.engagement_points())
    try:
        item = LearningContentV1("Test", "General")
    except TypeError as e:
        print(f"Cannot create abstract content: {e}")

    print("\n=== Approach 2: Validation + Detail Hooks ===")
    c4 = VideoLessonV2("Interfaces in Python", "OOP", 30, "4K")
    c5 = ArticleLessonV2("Duck Typing Notes", "OOP", 430)
    c6 = LiveSessionV2("Architecture Review", "System Design", 50, "Selin Kaya")
    learning_path_report_v2([c4, c5, c6])
    try:
        bad_article = ArticleLessonV2("Broken", "Test", 0)
    except ValueError as e:
        print(f"Error caught: {e}")

    print("\n=== Approach 3: Intermediate Timed-Content Class ===")
    c7 = VideoLessonV3("Abstract Methods", "OOP", 18, "720p")
    c8 = ArticleLessonV3("SOLID Summary", "Design", 1200)
    c9 = LiveSessionV3("Weekly Mentor Session", "Career", 35, "Bora Demir")
    learning_path_report_v3([c7, c8, c9])
    print(c9.summary())
