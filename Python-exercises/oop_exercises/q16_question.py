"""
QUESTION 16: The Device Repair Workshop

In a busy repair workshop, technicians handle phones, laptops, and game
consoles. The manager, Cenk, noticed that every repair job follows the same
general workflow: diagnose the issue, perform the repair, and run a final
check. But the exact details of those steps depend on the device type.

He wants one abstract parent class that enforces those required steps, while
each concrete repair class customizes the details. He also wants a shared
method that processes any repair job in a consistent order.

Here's what Cenk needs:

- An abstract base class called RepairJob with:
    - customer_name
    - device_name
    - issue_description
- Every repair job MUST implement:
    - diagnose()
    - repair()
    - final_check()
- The base class should have:
    - short_ticket() -> returns:
      "[PhoneRepair] Ayse - iPhone 12"
    - process_job() -> returns a multi-line string containing:
        1. the diagnosis result
        2. the repair result
        3. the final check result
        4. "Job complete for <customer_name>"
- A PhoneRepair subclass with an extra screen_guard_replaced attribute.
  Its final check should mention a touch test.
- A LaptopRepair subclass with an extra cleaned_fan attribute.
  Its final check should mention keyboard and temperature tests.
- A ConsoleRepair subclass with an extra controller_tested attribute.
  Its final check should mention HDMI and controller tests.
- Write a function workshop_queue_report(jobs) that takes a mixed list of
  repair jobs and prints each short ticket followed by process_job().

Create the abstract base class and the three concrete repair classes.

Test with:
    j1 = PhoneRepair("Ayse", "iPhone 12", "Cracked screen", True)
    j2 = LaptopRepair("Kerem", "Lenovo ThinkPad", "Overheating", True)
    j3 = ConsoleRepair("Derya", "PlayStation 5", "No image output", True)

    workshop_queue_report([j1, j2, j3])
    print(j1.short_ticket())
    print(j2.process_job())

    # This should raise TypeError:
    # job = RepairJob("Test", "Device", "Unknown")

OOP Concepts: Abstract Base Classes (ABC), template method pattern, polymorphism, method overriding
"""
