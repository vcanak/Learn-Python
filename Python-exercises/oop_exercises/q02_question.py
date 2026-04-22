"""
QUESTION 2: The Animal Shelter

Deniz volunteers at a local animal shelter on weekends. The shelter takes
care of dogs, cats, and birds. She noticed that the staff fills out the same
paperwork differently for each animal type and thought: "This could be a
Python program!"

Here's what Deniz needs:

- Every animal in the shelter has a name, age, and a vaccinated status
  (True/False, default False).
- All animals can be vaccinated (sets vaccinated to True).
- Each animal makes a different sound:
    Dogs say "Hav hav!", Cats say "Miyav!", Birds say "Cik cik!"
- Each animal has an info card that prints like:
    "[Dog] Karabaş - Age: 3 - Vaccinated: Yes"
- Dogs have an additional attribute: breed (e.g., "Golden Retriever").
- Birds have an additional attribute: can_fly (True/False).
- Deniz wants a function called shelter_roll_call(animals) that takes a
  list of any animals and prints each one's info card followed by its sound.

Create a base Animal class and three subclasses: Dog, Cat, Bird.
Also write the shelter_roll_call function.

Test with:
    dog = Dog("Karabaş", 3, "Golden Retriever")
    cat = Cat("Tekir", 2)
    bird = Bird("Maviş", 1, can_fly=False)

    dog.vaccinate()
    shelter_roll_call([dog, cat, bird])

OOP Concepts: Inheritance, super(), method overriding, polymorphism
"""
