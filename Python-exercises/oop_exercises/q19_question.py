"""
QUESTION 19: The School Talent Show

At a school talent show, the organizer, Zeynep, has many different kinds of
acts: speeches, songs, and magic performances. She noticed that each act can
introduce itself, perform, and tell how long it takes, even though the acts
are very different.

She wants one lineup function that can work with any act object as long as it
provides the same method names. She does NOT want to use abstract classes for
this exercise.

Here's what Zeynep needs:

- Create three classes:
    - SpeechAct
    - SongAct
    - MagicAct
- Each class should store the information it needs and provide:
    - title_card()
    - perform()
    - duration_min()
- title_card() should return strings like:
    "[SpeechAct] Elif - Climate Awareness"
    "[SongAct] The Sparks - Dream Again"
    "[MagicAct] Mert - Floating Ring"
- SpeechAct should use:
    - speaker_name
    - topic
    - minutes
- SongAct should use:
    - band_name
    - song_title
    - minutes
    - instrument_count
- MagicAct should use:
    - magician_name
    - trick_name
    - minutes
    - uses_assistant
- Write a function talent_show_lineup(acts) that takes a mixed list of act
  objects, prints each title card, the perform() message, the duration, and
  the total show time at the end.

You may use a shared parent class if you want, but do NOT use abstract
classes. The main goal is polymorphism through a shared interface.

Test with:
    a1 = SpeechAct("Elif", "Climate Awareness", 4)
    a2 = SongAct("The Sparks", "Dream Again", 5, 4)
    a3 = MagicAct("Mert", "Floating Ring", 6, True)

    talent_show_lineup([a1, a2, a3])
    print(a2.perform())
    print(a3.duration_min())

OOP Concepts: Polymorphism, duck typing, shared method interface, optional inheritance
"""
