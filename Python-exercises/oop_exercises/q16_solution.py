"""
SOLUTION 16: The Device Repair Workshop

Why we need abstract classes here:
- Every repair job follows the same overall workflow, but each device type
  diagnoses, repairs, and checks itself differently.
- An abstract class helps us enforce those required steps while still
  letting each repair class customize the details.

Purpose of this exercise:
- Show how abstract classes and polymorphism support a shared workflow,
  especially through a template-method style process_job() method.

Simple analogy:
- A workshop manager gives every technician the same checklist headings,
  but the actual work written under each heading depends on the device.

Three different approaches demonstrated.
"""
from abc import ABC, abstractmethod


# ============================================================
# APPROACH 1: Classic ABC with a shared process method
# ============================================================
# Why this approach:
# This version follows the question almost exactly. The parent class defines
# the workflow, and each child fills in the required steps.
# Analogy: one repair form with fixed sections that every technician must
# complete in order.
class RepairJobV1(ABC):
    def __init__(self, customer_name, device_name, issue_description):
        self.customer_name = customer_name
        self.device_name = device_name
        self.issue_description = issue_description

    @abstractmethod
    def diagnose(self):
        pass

    @abstractmethod
    def repair(self):
        pass

    @abstractmethod
    def final_check(self):
        pass

    def short_ticket(self):
        return f"[{type(self).__name__}] {self.customer_name} - {self.device_name}"

    def process_job(self):
        return "\n".join(
            [
                f"Diagnosis: {self.diagnose()}",
                f"Repair: {self.repair()}",
                f"Final check: {self.final_check()}",
                f"Job complete for {self.customer_name}",
            ]
        )


class PhoneRepairV1(RepairJobV1):
    def __init__(self, customer_name, device_name, issue_description, screen_guard_replaced):
        super().__init__(customer_name, device_name, issue_description)
        self.screen_guard_replaced = screen_guard_replaced

    def diagnose(self):
        return f"Phone inspected. Main issue found: {self.issue_description}."

    def repair(self):
        if self.screen_guard_replaced:
            return "Screen repaired and a new screen guard was installed."
        return "Phone repaired without replacing the screen guard."

    def final_check(self):
        return "Touch test and speaker test passed."


class LaptopRepairV1(RepairJobV1):
    def __init__(self, customer_name, device_name, issue_description, cleaned_fan):
        super().__init__(customer_name, device_name, issue_description)
        self.cleaned_fan = cleaned_fan

    def diagnose(self):
        return f"Laptop diagnostics completed for: {self.issue_description}."

    def repair(self):
        if self.cleaned_fan:
            return "Cooling system serviced and internal fan cleaned."
        return "Laptop repaired without extra fan cleaning."

    def final_check(self):
        return "Keyboard test and temperature test passed."


class ConsoleRepairV1(RepairJobV1):
    def __init__(self, customer_name, device_name, issue_description, controller_tested):
        super().__init__(customer_name, device_name, issue_description)
        self.controller_tested = controller_tested

    def diagnose(self):
        return f"Console checked for output issues: {self.issue_description}."

    def repair(self):
        return "Console video port and internal connectors were repaired."

    def final_check(self):
        if self.controller_tested:
            return "HDMI test and controller test passed."
        return "HDMI test passed. Controller test skipped."


def workshop_queue_report_v1(jobs):
    print("=" * 60)
    print("WORKSHOP QUEUE REPORT")
    print("=" * 60)
    for job in jobs:
        print(job.short_ticket())
        print(job.process_job())
        print()


# ============================================================
# APPROACH 2: ABC with helper notes and cleaner formatting
# ============================================================
# Why this approach:
# After the basic idea is clear, we can move repeated formatting into the
# parent class and let subclasses focus on their device-specific notes.
# Analogy: the workshop now uses a cleaner ticket template, but the repair
# specialists still write their own device notes.
class RepairJobV2(ABC):
    def __init__(self, customer_name, device_name, issue_description):
        self.customer_name = customer_name
        self.device_name = device_name
        self.issue_description = issue_description

    @abstractmethod
    def diagnose(self):
        pass

    @abstractmethod
    def repair(self):
        pass

    @abstractmethod
    def final_check(self):
        pass

    def short_ticket(self):
        return f"[{type(self).__name__}] {self.customer_name} - {self.device_name}"

    def _job_lines(self):
        return [
            ("Diagnosis", self.diagnose()),
            ("Repair", self.repair()),
            ("Final check", self.final_check()),
            ("Status", f"Job complete for {self.customer_name}"),
        ]

    def process_job(self):
        return "\n".join(f"{label}: {message}" for label, message in self._job_lines())


class PhoneRepairV2(RepairJobV2):
    def __init__(self, customer_name, device_name, issue_description, screen_guard_replaced):
        super().__init__(customer_name, device_name, issue_description)
        self.screen_guard_replaced = screen_guard_replaced

    def diagnose(self):
        return f"Display assembly inspected because of {self.issue_description.lower()}."

    def repair(self):
        extra = " Screen guard replaced." if self.screen_guard_replaced else ""
        return f"Phone components reassembled after screen service.{extra}"

    def final_check(self):
        return "Touch response and brightness test passed."


class LaptopRepairV2(RepairJobV2):
    def __init__(self, customer_name, device_name, issue_description, cleaned_fan):
        super().__init__(customer_name, device_name, issue_description)
        self.cleaned_fan = cleaned_fan

    def diagnose(self):
        return f"Heat and performance checks completed for {self.issue_description.lower()}."

    def repair(self):
        extra = " Internal fan was cleaned." if self.cleaned_fan else ""
        return f"Cooling path restored and thermal paste checked.{extra}"

    def final_check(self):
        return "Keyboard test and temperature stability test passed."


class ConsoleRepairV2(RepairJobV2):
    def __init__(self, customer_name, device_name, issue_description, controller_tested):
        super().__init__(customer_name, device_name, issue_description)
        self.controller_tested = controller_tested

    def diagnose(self):
        return f"Signal path inspected because of {self.issue_description.lower()}."

    def repair(self):
        return "Console port alignment corrected and video output restored."

    def final_check(self):
        if self.controller_tested:
            return "HDMI signal and controller pairing tests passed."
        return "HDMI signal test passed. Controller pairing was not tested."


def workshop_queue_report_v2(jobs):
    print("=" * 60)
    print("WORKSHOP QUEUE REPORT")
    print("=" * 60)
    for job in jobs:
        print(job.short_ticket())
        print(job.process_job())
        print()


# ============================================================
# APPROACH 3: Template method with abstract test hooks
# ============================================================
# Why this approach:
# This version pushes the shared workflow a little further. The parent class
# builds the final check from abstract test hooks so subclasses can supply
# their own quality-control checklist.
# Analogy: the manager keeps the same final checklist template, but each
# device type chooses which tests appear on that checklist.
class RepairJobV3(ABC):
    def __init__(self, customer_name, device_name, issue_description):
        self.customer_name = customer_name
        self.device_name = device_name
        self.issue_description = issue_description

    @abstractmethod
    def diagnose(self):
        pass

    @abstractmethod
    def repair(self):
        pass

    @abstractmethod
    def test_items(self):
        pass

    def final_check(self):
        return ", ".join(self.test_items()) + " passed."

    def short_ticket(self):
        return f"[{type(self).__name__}] {self.customer_name} - {self.device_name}"

    def process_job(self):
        return "\n".join(
            [
                f"Diagnosis: {self.diagnose()}",
                f"Repair: {self.repair()}",
                f"Final check: {self.final_check()}",
                f"Job complete for {self.customer_name}",
            ]
        )


class PhoneRepairV3(RepairJobV3):
    def __init__(self, customer_name, device_name, issue_description, screen_guard_replaced):
        super().__init__(customer_name, device_name, issue_description)
        self.screen_guard_replaced = screen_guard_replaced

    def diagnose(self):
        return f"Phone error source confirmed: {self.issue_description}."

    def repair(self):
        if self.screen_guard_replaced:
            return "Display module repaired and new screen guard applied."
        return "Display module repaired."

    def test_items(self):
        return ["Touch test", "speaker test"]


class LaptopRepairV3(RepairJobV3):
    def __init__(self, customer_name, device_name, issue_description, cleaned_fan):
        super().__init__(customer_name, device_name, issue_description)
        self.cleaned_fan = cleaned_fan

    def diagnose(self):
        return f"Laptop repair path confirmed for {self.issue_description.lower()}."

    def repair(self):
        if self.cleaned_fan:
            return "Cooling system repaired and fan cleaning completed."
        return "Cooling system repaired."

    def test_items(self):
        return ["Keyboard test", "temperature test"]


class ConsoleRepairV3(RepairJobV3):
    def __init__(self, customer_name, device_name, issue_description, controller_tested):
        super().__init__(customer_name, device_name, issue_description)
        self.controller_tested = controller_tested

    def diagnose(self):
        return f"Console output issue verified: {self.issue_description}."

    def repair(self):
        return "Video output channel repaired and connection points secured."

    def test_items(self):
        tests = ["HDMI test"]
        if self.controller_tested:
            tests.append("controller test")
        return tests


def workshop_queue_report_v3(jobs):
    print("=" * 60)
    print("WORKSHOP QUEUE REPORT")
    print("=" * 60)
    for job in jobs:
        print(job.short_ticket())
        print(job.process_job())
        print()


# ============================================================
# TEST
# ============================================================
if __name__ == "__main__":
    print("=== Approach 1: Classic ABC + Shared Workflow ===")
    j1 = PhoneRepairV1("Ayse", "iPhone 12", "Cracked screen", True)
    j2 = LaptopRepairV1("Kerem", "Lenovo ThinkPad", "Overheating", True)
    j3 = ConsoleRepairV1("Derya", "PlayStation 5", "No image output", True)
    workshop_queue_report_v1([j1, j2, j3])
    print(j1.short_ticket())
    print(j2.process_job())
    try:
        job = RepairJobV1("Test", "Device", "Unknown")
    except TypeError as e:
        print(f"Cannot create abstract repair job: {e}")

    print("\n=== Approach 2: Helper Notes + Formatting ===")
    j4 = PhoneRepairV2("Mina", "Samsung S23", "Broken display", False)
    j5 = LaptopRepairV2("Ozan", "MacBook Air", "High temperature", True)
    j6 = ConsoleRepairV2("Baris", "Xbox Series X", "No signal", False)
    workshop_queue_report_v2([j4, j5, j6])

    print("\n=== Approach 3: Template Method + Test Hooks ===")
    j7 = PhoneRepairV3("Selin", "iPhone 14", "Touch not responding", True)
    j8 = LaptopRepairV3("Deniz", "Dell XPS", "Fan noise", False)
    j9 = ConsoleRepairV3("Emre", "Nintendo Switch", "Dock output issue", True)
    workshop_queue_report_v3([j7, j8, j9])
    print(j9.final_check())
