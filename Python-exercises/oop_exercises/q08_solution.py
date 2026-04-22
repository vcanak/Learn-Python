"""
SOLUTION 8: The RPG Game
Three different approaches demonstrated.
"""

# ============================================================
# APPROACH 1: Classic multiple inheritance with mixins
# ============================================================
class CharacterV1:
    def __init__(self, name, health=100):
        self.name = name
        self.health = health

    def introduce(self):
        print(f"I am {self.name}, HP: {self.health}")


class WarriorMixinV1:
    strength = 20

    def attack(self):
        print(f"{self.name} attacks with strength {self.strength}!")


class MageMixinV1:
    mana = 50

    def cast_spell(self, spell_name):
        if self.mana < 10:
            print("Not enough mana!")
            return
        self.mana -= 10
        print(f"{self.name} casts {spell_name}! (Mana left: {self.mana})")


class HealerMixinV1:
    heal_power = 15

    def heal(self, target):
        target.health += self.heal_power
        print(
            f"{self.name} heals {target.name} for {self.heal_power} HP! "
            f"({target.name} HP: {target.health})"
        )


class PaladinV1(CharacterV1, WarriorMixinV1, HealerMixinV1):
    pass


class BattleMageV1(CharacterV1, WarriorMixinV1, MageMixinV1):
    pass


# ============================================================
# APPROACH 2: Using super() cooperatively with **kwargs
# ============================================================
class CharacterV2:
    def __init__(self, name, health=100, **kwargs):
        super().__init__(**kwargs)
        self.name = name
        self.health = health

    def introduce(self):
        print(f"I am {self.name}, HP: {self.health}")

    def status(self):
        return f"{self.name} (HP: {self.health})"


class WarriorMixinV2:
    def __init__(self, strength=20, **kwargs):
        super().__init__(**kwargs)
        self.strength = strength

    def attack(self):
        print(f"{self.name} attacks with strength {self.strength}!")

    def status(self):
        base = super().status()
        return f"{base} [STR: {self.strength}]"


class MageMixinV2:
    def __init__(self, mana=50, **kwargs):
        super().__init__(**kwargs)
        self.mana = mana

    def cast_spell(self, spell_name):
        if self.mana < 10:
            print("Not enough mana!")
            return
        self.mana -= 10
        print(f"{self.name} casts {spell_name}! (Mana left: {self.mana})")

    def status(self):
        base = super().status()
        return f"{base} [MANA: {self.mana}]"


class HealerMixinV2:
    def __init__(self, heal_power=15, **kwargs):
        super().__init__(**kwargs)
        self.heal_power = heal_power

    def heal(self, target):
        target.health += self.heal_power
        print(
            f"{self.name} heals {target.name} for {self.heal_power} HP! "
            f"({target.name} HP: {target.health})"
        )

    def status(self):
        base = super().status()
        return f"{base} [HEAL: {self.heal_power}]"


class PaladinV2(WarriorMixinV2, HealerMixinV2, CharacterV2):
    def __init__(self, name, **kwargs):
        super().__init__(name=name, **kwargs)


class BattleMageV2(WarriorMixinV2, MageMixinV2, CharacterV2):
    def __init__(self, name, **kwargs):
        super().__init__(name=name, **kwargs)


# ============================================================
# APPROACH 3: Composition over inheritance (alternative design)
# ============================================================
class Ability:
    def use(self, character, **kwargs):
        raise NotImplementedError


class MeleeAttack(Ability):
    def __init__(self, strength=20):
        self.strength = strength

    def use(self, character, **kwargs):
        print(f"{character.name} attacks with strength {self.strength}!")


class SpellCast(Ability):
    def __init__(self, mana=50):
        self.mana = mana

    def use(self, character, spell_name="Unknown", **kwargs):
        if self.mana < 10:
            print("Not enough mana!")
            return
        self.mana -= 10
        print(f"{character.name} casts {spell_name}! (Mana left: {self.mana})")


class HealingTouch(Ability):
    def __init__(self, heal_power=15):
        self.heal_power = heal_power

    def use(self, character, target=None, **kwargs):
        if target is None:
            target = character
        target.health += self.heal_power
        print(
            f"{character.name} heals {target.name} for {self.heal_power} HP! "
            f"({target.name} HP: {target.health})"
        )


class CharacterV3:
    def __init__(self, name, health=100):
        self.name = name
        self.health = health
        self.abilities = {}

    def add_ability(self, name, ability):
        self.abilities[name] = ability
        return self

    def use_ability(self, name, **kwargs):
        if name not in self.abilities:
            print(f"{self.name} doesn't have ability: {name}")
            return
        self.abilities[name].use(self, **kwargs)

    def introduce(self):
        ability_names = ", ".join(self.abilities.keys()) or "none"
        print(f"I am {self.name}, HP: {self.health}, Abilities: {ability_names}")


# ============================================================
# TEST
# ============================================================
if __name__ == "__main__":
    print("=== Approach 1: Classic Mixins ===")
    paladin = PaladinV1("Arthas")
    mage = BattleMageV1("Gandalf")
    villager = CharacterV1("Köylü Mehmet")

    paladin.introduce()
    paladin.attack()
    paladin.heal(villager)
    print(f"Villager HP: {villager.health}")

    mage.introduce()
    mage.attack()
    mage.cast_spell("Fireball")
    mage.cast_spell("Ice Storm")

    print(f"\nPaladin MRO: {[c.__name__ for c in PaladinV1.__mro__]}")
    print(f"BattleMage MRO: {[c.__name__ for c in BattleMageV1.__mro__]}")

    print("\n=== Approach 2: Cooperative super() with **kwargs ===")
    paladin2 = PaladinV2("Uther", strength=25, heal_power=20)
    mage2 = BattleMageV2("Jaina", mana=80)
    target2 = CharacterV2("Villager")

    paladin2.introduce()
    print(paladin2.status())
    paladin2.attack()
    paladin2.heal(target2)

    mage2.introduce()
    print(mage2.status())
    mage2.cast_spell("Blizzard")

    print(f"\nPaladin MRO: {[c.__name__ for c in PaladinV2.__mro__]}")

    print("\n=== Approach 3: Composition (Abilities as Objects) ===")
    paladin3 = CharacterV3("Tirion")
    paladin3.add_ability("attack", MeleeAttack(30))
    paladin3.add_ability("heal", HealingTouch(25))

    mage3 = CharacterV3("Medivh")
    mage3.add_ability("attack", MeleeAttack(10))
    mage3.add_ability("spell", SpellCast(60))

    npc = CharacterV3("Köylü")

    paladin3.introduce()
    paladin3.use_ability("attack")
    paladin3.use_ability("heal", target=npc)
    print(f"NPC HP: {npc.health}")

    mage3.introduce()
    mage3.use_ability("spell", spell_name="Arcane Blast")
    mage3.use_ability("spell", spell_name="Pyroblast")
