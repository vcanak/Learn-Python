"""
QUESTION 22: The Concert Ticket Counter

Emre is building a small concert ticket system. The system should not crash
just because one booking request is wrong. Instead, it should explain exactly
what kind of booking problem happened.

He has noticed that not all errors are the same:
- some requests mention seats that do not exist
- some seats are already sold
- some payments are not enough

Using one generic error message for everything would make the system hard to
debug and hard to use. He wants custom exceptions so each problem type is
clear and can be handled differently.

Here is what Emre needs:

- Create a custom exception hierarchy:
    - TicketError as the base custom exception
    - InvalidSeatError
    - SeatAlreadyBookedError
    - PaymentError
- A ConcertTicketCounter class with:
    - event_name
    - seats
    - booked_seats
- seats should be a dictionary like:
    {"A1": 300, "A2": 300, "B1": 220}
- booked_seats should track sold seat codes.
- A method book_ticket(seat_code, paid_amount) that:
    - raises InvalidSeatError if the seat does not exist
    - raises SeatAlreadyBookedError if the seat is already sold
    - raises PaymentError if paid_amount is less than the seat price
    - books the seat and returns a receipt string if everything is valid
- A method booking_status() that returns a multi-line string showing:
    - event name
    - total seats
    - booked seats
    - available seats
- Write a function safe_booking(counter, seat_code, paid_amount) that:
    - calls book_ticket()
    - catches each custom exception separately
    - returns a friendly message for each failure type
    - returns the receipt if the booking succeeds

Create the exception classes, the ticket counter class, and the helper
function.

Test with:
    seats = {"A1": 300, "A2": 300, "B1": 220}
    counter = ConcertTicketCounter("Spring Jazz Night", seats)

    print(safe_booking(counter, "A1", 300))   # success
    print(safe_booking(counter, "A1", 300))   # already booked
    print(safe_booking(counter, "B1", 150))   # payment error
    print(safe_booking(counter, "C9", 500))   # invalid seat
    print(counter.booking_status())

Python Concepts: custom exceptions, exception hierarchy, raising exceptions, specific except blocks
"""
