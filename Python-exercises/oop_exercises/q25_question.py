"""
QUESTION 25: The Clinic Appointment Desk

A private clinic receives appointment requests as CSV files. Some rows are
perfect, but some are broken:
- a patient name may be missing
- a time may be written in the wrong format
- two patients may accidentally be given the same doctor, day, and time slot

The clinic manager, Burcu, does not want one bad row to crash the whole import.
She wants the valid appointments to be kept, the invalid rows to be explained
clearly, and the final approved appointments to be exported to a new CSV file.

This exercise should combine CSV file operations, custom exceptions, and OOP.

Here is what Burcu needs:

- Create a custom exception hierarchy:
    - AppointmentError as the base exception
    - MissingFieldError
    - InvalidTimeError
    - DuplicateAppointmentError

- Create an Appointment class with:
    - patient_name
    - doctor_name
    - day
    - time_slot
- The Appointment class should have:
    - slot_key() -> returns a tuple that uniquely identifies the appointment
      slot by doctor, day, and time
    - to_csv_row() -> returns a dictionary for csv.DictWriter
    - __str__ -> readable summary

- Create an AppointmentArchive class with:
    - clinic_name
    - appointments
    - error_log
- appointments should store valid Appointment objects.
- error_log should store readable messages for rows that failed.
- The AppointmentArchive class should have:
    - add_appointment(appointment)
        - raises DuplicateAppointmentError if another appointment already uses
          the same doctor, day, and time slot
    - load_from_csv(file_path)
        - reads a CSV file using csv.DictReader
        - expected columns:
            patient_name,doctor_name,day,time_slot
        - if any required field is empty, raise MissingFieldError
        - if time_slot is not in HH:MM format, raise InvalidTimeError
        - the clinic only accepts half-hour slots from 09:00 to 17:30
        - catches each custom exception separately
        - stores readable error messages in error_log
        - continues processing the rest of the file
    - save_confirmed(file_path)
        - writes all valid appointments to a CSV file
    - summary()
        - returns a multi-line string showing:
            - clinic name
            - confirmed appointment count
            - logged error count
            - confirmed schedule
            - logged errors

- Write a function run_appointment_import(archive, input_file, output_file)
  that:
    - calls load_from_csv()
    - calls save_confirmed()
    - returns a readable multi-line report

Create the exception classes, the Appointment class, the archive class, and
the helper function.

Use a CSV file like this for testing:
    patient_name,doctor_name,day,time_slot
    Elif Kaya,Dr. Acar,Monday,09:00
    Can Demir,Dr. Acar,Monday,09:00
    Mert Yildiz,Dr. Soylu,Monday,17:90
    ,Dr. Yilmaz,Tuesday,10:30
    Zeynep Arslan,Dr. Yilmaz,Tuesday,10:30

Test with:
    archive = AppointmentArchive("Sunrise Clinic")

    print(run_appointment_import(
        archive,
        "q25_sample_appointments.csv",
        "q25_confirmed_appointments.csv"
    ))

    print()
    print(archive.summary())

Python Concepts: custom exceptions, CSV file operations, object collaboration, validation, specific except blocks
"""
