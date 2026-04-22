"""
SOLUTION 2: The Animal Shelter
Three different approaches demonstrated.
"""

# ============================================================
# APPROACH 1: Classic inheritance with method overriding
# ============================================================
class AnimalV1:
    def __init__(self, name, age):
        self.name = name
        self.age = age
        self.vaccinated = False

    def vaccinate(self):
        self.vaccinated = True
        print(f"{self.name} has been vaccinated!")

    def sound(self):
        return "..."

    def info_card(self):
        vax = "Yes" if self.vaccinated else "No"
        animal_type = type(self).__name__
        return f"[{animal_type}] {self.name} - Age: {self.age} - Vaccinated: {vax}"


class DogV1(AnimalV1):
    def __init__(self, name, age, breed):
        super().__init__(name, age)
        self.breed = breed

    def sound(self):
        return "Hav hav!"

    def info_card(self):
        return f"{super().info_card()} - Breed: {self.breed}"


class CatV1(AnimalV1):
    def sound(self):
        return "Miyav!"


class BirdV1(AnimalV1):
    def __init__(self, name, age, can_fly=True):
        super().__init__(name, age)
        self.can_fly = can_fly

    def sound(self):
        return "Cik cik!"

    def info_card(self):
        fly = "Yes" if self.can_fly else "No"
        return f"{super().info_card()} - Can Fly: {fly}"


def shelter_roll_call_v1(animals):
    print("=" * 50)
    print("SHELTER ROLL CALL")
    print("=" * 50)
    for animal in animals:
        print(animal.info_card())
        print(f"  Sound: {animal.sound()}")
        print()


# ============================================================
# APPROACH 2: Using __str__ and a sound map dictionary
# ============================================================
class AnimalV2:
    SOUND_MAP = {}

    def __init__(self, name, age):
        self.name = name
        self.age = age
        self.vaccinated = False

    def vaccinate(self):
        self.vaccinated = True

    def sound(self):
        return self.SOUND_MAP.get(type(self).__name__, "...")

    def __str__(self):
        vax = "Yes" if self.vaccinated else "No"
        return f"[{type(self).__name__}] {self.name} - Age: {self.age} - Vaccinated: {vax}"


class DogV2(AnimalV2):
    SOUND_MAP = {"DogV2": "Hav hav!"}

    def __init__(self, name, age, breed):
        super().__init__(name, age)
        self.breed = breed

    def __str__(self):
        return f"{super().__str__()} - Breed: {self.breed}"


class CatV2(AnimalV2):
    SOUND_MAP = {"CatV2": "Miyav!"}


class BirdV2(AnimalV2):
    SOUND_MAP = {"BirdV2": "Cik cik!"}

    def __init__(self, name, age, can_fly=True):
        super().__init__(name, age)
        self.can_fly = can_fly

    def __str__(self):
        fly = "Yes" if self.can_fly else "No"
        return f"{super().__str__()} - Can Fly: {fly}"


def shelter_roll_call_v2(animals):
    print("=" * 50)
    print("SHELTER ROLL CALL")
    print("=" * 50)
    for animal in animals:
        print(animal)
        print(f"  Sound: {animal.sound()}")
        print()


# ============================================================
# APPROACH 3: Using class attributes for sound + formatted output
# ============================================================
class AnimalV3:
    _sound = "..."
    _label = "Animal"

    def __init__(self, name, age):
        self.name = name
        self.age = age
        self.vaccinated = False

    def vaccinate(self):
        self.vaccinated = True

    def sound(self):
        return self._sound

    def _extra_info(self):
        return ""

    def info_card(self):
        vax = "Yes" if self.vaccinated else "No"
        base = f"[{self._label}] {self.name} - Age: {self.age} - Vaccinated: {vax}"
        extra = self._extra_info()
        return f"{base} - {extra}" if extra else base


class DogV3(AnimalV3):
    _sound = "Hav hav!"
    _label = "Dog"

    def __init__(self, name, age, breed):
        super().__init__(name, age)
        self.breed = breed

    def _extra_info(self):
        return f"Breed: {self.breed}"


class CatV3(AnimalV3):
    _sound = "Miyav!"
    _label = "Cat"


class BirdV3(AnimalV3):
    _sound = "Cik cik!"
    _label = "Bird"

    def __init__(self, name, age, can_fly=True):
        super().__init__(name, age)
        self.can_fly = can_fly

    def _extra_info(self):
        return f"Can Fly: {'Yes' if self.can_fly else 'No'}"


def shelter_roll_call_v3(animals):
    print("=" * 50)
    print("SHELTER ROLL CALL")
    print("=" * 50)
    for animal in animals:
        print(animal.info_card())
        print(f"  Sound: {animal.sound()}")
        print()


# ============================================================
# TEST
# ============================================================
if __name__ == "__main__":
    print("=== Approach 1: Classic Inheritance ===\n")
    dog = DogV1("Karabaş", 3, "Golden Retriever")
    cat = CatV1("Tekir", 2)
    bird = BirdV1("Maviş", 1, can_fly=False)
    dog.vaccinate()
    shelter_roll_call_v1([dog, cat, bird])

    print("\n=== Approach 2: Sound Map + __str__ ===\n")
    dog2 = DogV2("Boncuk", 5, "Kangal")
    cat2 = CatV2("Pamuk", 1)
    bird2 = BirdV2("Sarı", 2, can_fly=True)
    cat2.vaccinate()
    shelter_roll_call_v2([dog2, cat2, bird2])

    print("\n=== Approach 3: Class Attributes + Template Method ===\n")
    dog3 = DogV3("Çomar", 4, "Akbaş")
    cat3 = CatV3("Minnoş", 3)
    bird3 = BirdV3("Muhabbet", 1, can_fly=True)
    bird3.vaccinate()
    shelter_roll_call_v3([dog3, cat3, bird3])
