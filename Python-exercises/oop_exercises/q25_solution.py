"""
SOLUTION 25: The Clinic Appointment Desk

Why CSV imports need careful validation:
- CSV files often come from outside the program, so they may contain missing
  values, formatting mistakes, or duplicate records.
- If one bad row crashes the whole import, the program becomes fragile.
- Custom exceptions let us explain exactly what went wrong while still keeping
  the valid rows.

Purpose of this exercise:
- Show how custom exceptions can describe business rules clearly.
- Show how csv.DictReader and csv.DictWriter fit naturally into an OOP design.
- Show how one archive object can keep both valid appointment objects and a
  readable error log.

Simple analogy:
- Imagine a clinic receptionist checking paper appointment forms. A few broken
  forms should not force the receptionist to throw the whole stack away. The
  good forms are accepted, and the bad forms are set aside with notes.

One clear approach is demonstrated below.
"""

import csv
import os


class AppointmentError(Exception):
    """Base class for appointment-related problems."""


class MissingFieldError(AppointmentError):
    """Raised when a required CSV field is empty."""


class InvalidTimeError(AppointmentError):
    """Raised when the time format or time range is invalid."""


class DuplicateAppointmentError(AppointmentError):
    """Raised when two appointments claim the same slot."""


class Appointment:
    """
    Store one confirmed appointment.

    Each Appointment object represents one valid row from the CSV import.
    """

    def __init__(self, patient_name, doctor_name, day, time_slot):
        self.patient_name = patient_name
        self.doctor_name = doctor_name
        self.day = day
        self.time_slot = time_slot

    def slot_key(self):
        """
        Return a tuple that uniquely identifies the appointment slot.

        The patient name is not included because two patients cannot share the
        same doctor, day, and time in this system.
        """
        return (self.doctor_name, self.day, self.time_slot)

    def to_csv_row(self):
        """
        Convert the object back into a dictionary for csv.DictWriter.
        """
        return {
            "patient_name": self.patient_name,
            "doctor_name": self.doctor_name,
            "day": self.day,
            "time_slot": self.time_slot,
        }

    def __str__(self):
        """
        Return a readable sentence for reports.
        """
        return (
            f"{self.day} {self.time_slot} - "
            f"{self.patient_name} with {self.doctor_name}"
        )


class AppointmentArchive:
    """
    Manage valid appointments and logged import errors.

    This is the central class of the exercise. It handles validation, duplicate
    checking, file reading, file writing, and reporting.
    """

    def __init__(self, clinic_name):
        self.clinic_name = clinic_name
        self.appointments = []
        self.error_log = []

    def add_appointment(self, appointment):
        """
        Add one appointment if its slot is still free.

        We compare slot_key() values so the duplicate rule stays easy to read.
        """
        for existing_appointment in self.appointments:
            if existing_appointment.slot_key() == appointment.slot_key():
                raise DuplicateAppointmentError(
                    f"Slot already taken: {appointment.day} {appointment.time_slot} "
                    f"with {appointment.doctor_name}."
                )

        self.appointments.append(appointment)

    def _validate_time_slot(self, time_slot):
        """
        Validate the time format and the clinic's accepted working hours.

        Accepted rules for this exercise:
        - format must be HH:MM
        - minutes must be 00 or 30
        - hour must be between 09 and 17 inclusive
        """
        parts = time_slot.split(":")
        if len(parts) != 2:
            raise InvalidTimeError(
                f"Time {time_slot!r} must use HH:MM format."
            )

        try:
            hour = int(parts[0])
            minute = int(parts[1])
        except ValueError as error:
            raise InvalidTimeError(
                f"Time {time_slot!r} contains non-numeric values."
            ) from error

        if minute not in (0, 30):
            raise InvalidTimeError(
                f"Time {time_slot!r} must use 00 or 30 minutes."
            )

        if not 9 <= hour <= 17:
            raise InvalidTimeError(
                f"Time {time_slot!r} is outside clinic hours."
            )

    def _appointment_from_row(self, row):
        """
        Validate one CSV row and build an Appointment object.

        This helper keeps load_from_csv() shorter and easier to follow.
        """
        patient_name = row.get("patient_name", "").strip()
        doctor_name = row.get("doctor_name", "").strip()
        day = row.get("day", "").strip()
        time_slot = row.get("time_slot", "").strip()

        if not patient_name:
            raise MissingFieldError("patient_name is required.")

        if not doctor_name:
            raise MissingFieldError("doctor_name is required.")

        if not day:
            raise MissingFieldError("day is required.")

        if not time_slot:
            raise MissingFieldError("time_slot is required.")

        self._validate_time_slot(time_slot)

        return Appointment(patient_name, doctor_name, day, time_slot)

    def load_from_csv(self, file_path):
        """
        Import appointments from a CSV file.

        The key learning goal is that each row is handled independently, so one
        broken row does not stop the rest of the import.
        """
        imported_count = 0
        logged_errors = 0

        with open(file_path, "r", newline="", encoding="utf-8") as file:
            reader = csv.DictReader(file)

            # start=2 means the first data row is treated as line 2 because
            # line 1 is the CSV header row.
            for line_number, row in enumerate(reader, start=2):
                if not any(row.values()):
                    continue

                try:
                    appointment = self._appointment_from_row(row)
                    self.add_appointment(appointment)
                except MissingFieldError as error:
                    self.error_log.append(
                        f"Line {line_number}: missing field. {error}"
                    )
                    logged_errors += 1
                except InvalidTimeError as error:
                    self.error_log.append(
                        f"Line {line_number}: invalid time. {error}"
                    )
                    logged_errors += 1
                except DuplicateAppointmentError as error:
                    self.error_log.append(
                        f"Line {line_number}: duplicate appointment. {error}"
                    )
                    logged_errors += 1
                else:
                    imported_count += 1

        return (
            f"Imported {imported_count} appointments from {file_path!r}. "
            f"Logged issues: {logged_errors}."
        )

    def save_confirmed(self, file_path):
        """
        Export only the valid appointments to a clean CSV file.
        """
        fieldnames = ["patient_name", "doctor_name", "day", "time_slot"]

        with open(file_path, "w", newline="", encoding="utf-8") as file:
            writer = csv.DictWriter(file, fieldnames=fieldnames)
            writer.writeheader()

            for appointment in self.appointments:
                writer.writerow(appointment.to_csv_row())

        return f"Saved confirmed appointments to {file_path!r}."

    def summary(self):
        """
        Return a full text summary of valid appointments and logged problems.
        """
        lines = [
            "=" * 60,
            f"APPOINTMENT SUMMARY: {self.clinic_name}",
            "=" * 60,
            f"Confirmed appointments: {len(self.appointments)}",
            f"Logged errors: {len(self.error_log)}",
            "-" * 60,
        ]

        if self.appointments:
            lines.append("Confirmed schedule:")

            # Sort the output so the printed schedule is stable and easier to
            # read every time the program runs.
            for appointment in sorted(
                self.appointments,
                key=lambda item: (item.day, item.time_slot, item.doctor_name),
            ):
                lines.append(str(appointment))
        else:
            lines.append("Confirmed schedule: None")

        lines.append("-" * 60)

        if self.error_log:
            lines.append("Logged errors:")
            lines.extend(self.error_log)
        else:
            lines.append("Logged errors: None")

        return "\n".join(lines)


def run_appointment_import(archive, input_file, output_file):
    """
    Run the full appointment import/export workflow.
    """
    load_message = archive.load_from_csv(input_file)
    save_message = archive.save_confirmed(output_file)

    return "\n".join(
        [
            load_message,
            save_message,
            "",
            archive.summary(),
        ]
    )


if __name__ == "__main__":
    input_path = "q25_sample_appointments.csv"
    output_path = "q25_confirmed_appointments.csv"

    try:
        # Create a sample input CSV with both valid and invalid rows.
        with open(input_path, "w", newline="", encoding="utf-8") as file:
            writer = csv.writer(file)
            writer.writerow(["patient_name", "doctor_name", "day", "time_slot"])
            writer.writerow(["Elif Kaya", "Dr. Acar", "Monday", "09:00"])
            writer.writerow(["Can Demir", "Dr. Acar", "Monday", "09:00"])
            writer.writerow(["Mert Yildiz", "Dr. Soylu", "Monday", "17:90"])
            writer.writerow(["", "Dr. Yilmaz", "Tuesday", "10:30"])
            writer.writerow(["Zeynep Arslan", "Dr. Yilmaz", "Tuesday", "10:30"])

        archive = AppointmentArchive("Sunrise Clinic")
        print(run_appointment_import(archive, input_path, output_path))
        print()
        print("Exported CSV content:")
        with open(output_path, "r", encoding="utf-8") as file:
            print(file.read().strip())
    finally:
        for path in (input_path, output_path):
            if os.path.exists(path):
                os.remove(path)
