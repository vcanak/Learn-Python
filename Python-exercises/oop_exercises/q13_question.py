"""
QUESTION 13: The Smart Thermostat

Seda installed a smart thermostat in her apartment. She wants the program
to feel simple when used from the outside, but still protect invalid values
behind the scenes. She heard that Python properties can make code feel like
normal attribute access while still running validation logic.

Here's what Seda needs:

- A Thermostat class with:
    - room_name
    - current_temp
    - target_temp (default 22)
- target_temp should be a property:
    - it must only allow values between 10 and 30
    - otherwise it should raise ValueError
- current_temp should be read-only from outside the class.
  It should only change through a method called update_current_temp(new_temp)
- There should be a read-only property called mode:
    - "Heating" if current_temp < target_temp
    - "Cooling" if current_temp > target_temp
    - "Idle" if current_temp == target_temp
- There should be another read-only property called is_energy_saving
  that returns True if target_temp is between 18 and 22 inclusive
- Deleting target_temp should reset it back to the default value 22
- When printed, the thermostat should look like:
    "Living Room: Current 19C, Target 22C [Heating]"

Create the class and use @property, setter, and deleter features.

Test with:
    thermo = Thermostat("Living Room", 19)
    print(thermo.current_temp)      # 19
    print(thermo.target_temp)       # 22
    print(thermo.mode)              # Heating
    print(thermo.is_energy_saving)  # True

    thermo.target_temp = 24
    print(thermo.mode)              # Heating
    thermo.update_current_temp(24)
    print(thermo.mode)              # Idle

    del thermo.target_temp
    print(thermo.target_temp)       # 22

    thermo.target_temp = 35         # should raise ValueError

OOP Concepts: @property, getter/setter/deleter, validation, computed read-only properties
"""
from tkinter.constants import SEL_FIRST
















































