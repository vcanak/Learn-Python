"""
SOLUTION 13: The Smart Thermostat

Why we need properties:
- Sometimes an attribute should look simple from the outside but still run
  checks or calculations behind the scenes.
- Properties let us keep clean syntax like `thermo.target_temp` while still
  validating values and protecting internal state.

Purpose of this exercise:
- Show how getters, setters, deleters, and computed read-only properties
  help us build safe and expressive classes.

Simple analogy:
- A thermostat panel looks like it has simple buttons and numbers, but
  inside it is checking limits, deciding the mode, and resetting defaults.

Three different approaches demonstrated.
"""

# ============================================================
# APPROACH 1: Straightforward properties with validation
# ============================================================
# Why this approach:
# This is the cleanest introduction to properties. It focuses on the
# essential pattern: store data internally, expose it safely outside.
# Analogy: a receptionist who lets you ask for the room temperature but
# stops you from setting impossible values.
class ThermostatV1:
    DEFAULT_TARGET = 22

    def __init__(self, room_name, current_temp, target_temp=DEFAULT_TARGET):
        self.room_name = room_name
        self._current_temp = current_temp
        self._target_temp = ThermostatV1.DEFAULT_TARGET
        self.target_temp = target_temp

    @property
    def current_temp(self):
        return self._current_temp

    @property
    def target_temp(self):
        return self._target_temp

    @target_temp.setter
    def target_temp(self, value):
        if not 10 <= value <= 30:
            raise ValueError("Target temperature must be between 10 and 30.")
        self._target_temp = value

    @target_temp.deleter
    def target_temp(self):
        self._target_temp = ThermostatV1.DEFAULT_TARGET

    @property
    def mode(self):
        if self.current_temp < self.target_temp:
            return "Heating"
        if self.current_temp > self.target_temp:
            return "Cooling"
        return "Idle"

    @property
    def is_energy_saving(self):
        return 18 <= self.target_temp <= 22

    def update_current_temp(self, new_temp):
        self._current_temp = new_temp

    def __str__(self):
        return (
            f"{self.room_name}: Current {self.current_temp}C, "
            f"Target {self.target_temp}C [{self.mode}]"
        )


# ============================================================
# APPROACH 2: Validation helper + extra convenience property
# ============================================================
# Why this approach:
# Once the basic property pattern is clear, we move validation into a
# helper and add a convenience property to show that properties can also
# be used for readable computed values.
# Analogy: the same thermostat now has an extra display mode, but the same
# safety rules still apply underneath.
class ThermostatV2:
    DEFAULT_TARGET = 22

    def __init__(self, room_name, current_temp, target_temp=DEFAULT_TARGET):
        self.room_name = room_name
        self._current_temp = current_temp
        self._target_temp = ThermostatV2.DEFAULT_TARGET
        self.target_temp = target_temp

    @staticmethod
    def _validate_target(value):
        if not isinstance(value, (int, float)):
            raise TypeError("Target temperature must be a number.")
        if not 10 <= value <= 30:
            raise ValueError("Target temperature must be between 10 and 30.")

    @property
    def current_temp(self):
        return self._current_temp

    @property
    def target_temp(self):
        return self._target_temp

    @target_temp.setter
    def target_temp(self, value):
        self._validate_target(value)
        self._target_temp = value

    @target_temp.deleter
    def target_temp(self):
        self._target_temp = ThermostatV2.DEFAULT_TARGET

    @property
    def mode(self):
        if self.current_temp < self.target_temp:
            return "Heating"
        if self.current_temp > self.target_temp:
            return "Cooling"
        return "Idle"

    @property
    def is_energy_saving(self):
        return 18 <= self.target_temp <= 22

    @property
    def target_fahrenheit(self):
        return (self.target_temp * 9 / 5) + 32

    def update_current_temp(self, new_temp):
        self._current_temp = new_temp

    def nudge_target(self, amount):
        self.target_temp = self.target_temp + amount

    def __str__(self):
        return (
            f"{self.room_name}: Current {self.current_temp}C, "
            f"Target {self.target_temp}C [{self.mode}]"
        )


# ============================================================
# APPROACH 3: Using __slots__ and an extra computed property
# ============================================================
# Why this approach:
# This version keeps the property behavior but adds a more structured
# object layout and one more computed property for analysis.
# Analogy: a smart thermostat model with a more compact circuit board and
# a dashboard that also shows the temperature gap.
class ThermostatV3:
    __slots__ = ("room_name", "_current_temp", "_target_temp", "min_target", "max_target")

    def __init__(self, room_name, current_temp, target_temp=22, min_target=10, max_target=30):
        self.room_name = room_name
        self._current_temp = current_temp
        self.min_target = min_target
        self.max_target = max_target
        self._target_temp = 22
        self.target_temp = target_temp

    @property
    def current_temp(self):
        return self._current_temp

    @property
    def target_temp(self):
        return self._target_temp

    @target_temp.setter
    def target_temp(self, value):
        if not self.min_target <= value <= self.max_target:
            raise ValueError(
                f"Target temperature must be between {self.min_target} and {self.max_target}."
            )
        self._target_temp = value

    @target_temp.deleter
    def target_temp(self):
        self._target_temp = 22

    @property
    def mode(self):
        if self.current_temp < self.target_temp:
            return "Heating"
        if self.current_temp > self.target_temp:
            return "Cooling"
        return "Idle"

    @property
    def is_energy_saving(self):
        return 18 <= self.target_temp <= 22

    @property
    def temperature_gap(self):
        return self.target_temp - self.current_temp

    def update_current_temp(self, new_temp):
        self._current_temp = new_temp

    def __repr__(self):
        return (
            f"Thermostat('{self.room_name}', current_temp={self.current_temp}, "
            f"target_temp={self.target_temp})"
        )

    def __str__(self):
        return (
            f"{self.room_name}: Current {self.current_temp}C, "
            f"Target {self.target_temp}C [{self.mode}]"
        )


# ============================================================
# TEST
# ============================================================
if __name__ == "__main__":
    print("=== Approach 1: Straightforward Properties ===")
    thermo1 = ThermostatV1("Living Room", 19)
    print(thermo1.current_temp)
    print(thermo1.target_temp)
    print(thermo1.mode)
    print(thermo1.is_energy_saving)
    thermo1.target_temp = 24
    print(thermo1.mode)
    thermo1.update_current_temp(24)
    print(thermo1.mode)
    del thermo1.target_temp
    print(thermo1.target_temp)
    try:
        thermo1.target_temp = 35
    except ValueError as e:
        print(f"Error caught: {e}")

    print("\n=== Approach 2: Helper Validation + Convenience Property ===")
    thermo2 = ThermostatV2("Bedroom", 21, 20)
    print(thermo2)
    print(f"Target in Fahrenheit: {thermo2.target_fahrenheit:.1f}F")
    thermo2.nudge_target(2)
    print(thermo2)
    thermo2.update_current_temp(25)
    print(thermo2.mode)

    print("\n=== Approach 3: Slots + Computed Gap ===")
    thermo3 = ThermostatV3("Office", 17)
    print(thermo3)
    print(f"Temperature gap: {thermo3.temperature_gap}")
    thermo3.target_temp = 18
    print(repr(thermo3))
    del thermo3.target_temp
    print(thermo3)
