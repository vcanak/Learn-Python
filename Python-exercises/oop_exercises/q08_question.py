"""
QUESTION 8: The RPG Game

Kaan is building a simple RPG game for a school project. In his game,
characters can have multiple abilities that come from different sources.
A character might be both a Warrior and a Healer, or both a Mage and a
Thief. He needs to use multiple inheritance to mix these abilities.

Here's what Kaan's game needs:

- A base Character class with name and health (default 100).
  It should have an introduce() method: "I am Kaan, HP: 100"
- A Warrior mixin with:
    - strength attribute (default 20)
    - attack() method that prints: "Kaan attacks with strength 20!"
- A Mage mixin with:
    - mana attribute (default 50)
    - cast_spell(spell_name) method: "Kaan casts Fireball! (Mana left: 40)"
      Each spell costs 10 mana. If not enough mana, print "Not enough mana!"
- A Healer mixin with:
    - heal_power attribute (default 15)
    - heal(target) method that increases target's health by heal_power:
      "Kaan heals Ayşe for 15 HP! (Ayşe HP: 115)"
- A Paladin class that inherits from Character, Warrior, AND Healer.
- A BattleMage class that inherits from Character, Warrior, AND Mage.

Also: Print the MRO (Method Resolution Order) for Paladin and BattleMage
to understand how Python resolves method calls.

Test with:
    paladin = Paladin("Arthas")
    mage = BattleMage("Gandalf")
    villager = Character("Köylü Mehmet")

    paladin.introduce()
    paladin.attack()
    paladin.heal(villager)
    print(f"Villager HP: {villager.health}")

    mage.introduce()
    mage.attack()
    mage.cast_spell("Fireball")
    mage.cast_spell("Ice Storm")

    print(f"\nPaladin MRO: {[c.__name__ for c in Paladin.__mro__]}")
    print(f"BattleMage MRO: {[c.__name__ for c in BattleMage.__mro__]}")

OOP Concepts: Multiple inheritance, mixins, MRO, super() with MI, diamond problem
"""
