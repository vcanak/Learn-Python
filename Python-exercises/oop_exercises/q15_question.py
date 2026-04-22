"""
QUESTION 15: The Bootcamp Learning Path

An online Python bootcamp offers lessons in different formats: video lessons,
written articles, and live sessions. The instructor, Bora, wants the platform
to treat all of them as "learning content" while still letting each format
calculate its study time and engagement score in its own way.

He also wants each content type to expose a read-only label so reports can be
generated consistently without guessing from the outside.

Here's what Bora needs:

- An abstract base class called LearningContent with:
    - title
    - topic
- Every content item MUST implement:
    - study_time() -> returns estimated study time in minutes
    - engagement_points() -> returns a numeric score
    - a read-only property called content_type
- The base class should have:
    - summary() -> returns:
      "[VideoLesson] Polymorphism Basics - OOP"
    - study_card() -> returns a string showing the summary, study time,
      and engagement points
- A VideoLesson subclass with:
    - duration_min
    - resolution
  Study time should be duration_min.
  Engagement points should be duration_min * 2.
- An ArticleLesson subclass with:
    - word_count
  Study time should be 1 minute for every 200 words, rounded up, with a
  minimum of 1 minute.
  Engagement points should be study_time * 1.5.
- A LiveSession subclass with:
    - duration_min
    - speaker_name
  Study time should be duration_min.
  Engagement points should be duration_min * 3.
- Write a function learning_path_report(contents) that takes a mixed list of
  content objects, prints each study card, and prints the total engagement
  points at the end.

Create the abstract base class and the three concrete content classes.

Test with:
    c1 = VideoLesson("Polymorphism Basics", "OOP", 25, "1080p")
    c2 = ArticleLesson("Why Abstract Classes Matter", "OOP", 850)
    c3 = LiveSession("Design Patterns Q&A", "Advanced OOP", 40, "Dr. Eren")

    learning_path_report([c1, c2, c3])
    print(c2.content_type)          # ArticleLesson
    print(c3.engagement_points())   # 120

    # This should raise TypeError:
    # item = LearningContent("Test", "General")

OOP Concepts: Abstract Base Classes (ABC), abstract properties, polymorphism, computed behavior
"""
