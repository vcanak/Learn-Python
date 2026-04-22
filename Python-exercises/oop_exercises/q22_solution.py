"""
SOLUTION 22: The Concert Ticket Counter

Why custom exceptions matter here:
- Different failures should not be mixed into one vague error.
- If the program knows exactly what went wrong, it can respond in a clearer
  and more helpful way.
- Custom exception classes also make the code easier to maintain because the
  error types describe the business rules directly.

Purpose of this exercise:
- Show how to create a simple exception hierarchy.
- Show how raising specific exceptions makes catching them cleaner.

Simple analogy:
- A ticket desk can refuse a request for different reasons: the seat might
  not exist, it might already be sold, or the payment might be too low. A
  good staff member explains the real reason instead of saying only "error."

One clear approach is demonstrated below.
"""


class TicketError(Exception):
    """Base class for ticket-related problems."""


class InvalidSeatError(TicketError):
    """Raised when a seat code does not exist in the venue map."""


class SeatAlreadyBookedError(TicketError):
    """Raised when someone tries to book an already sold seat."""


class PaymentError(TicketError):
    """
    Raised when the payment is not enough for the seat price.

    This exception is intentionally "filled" with extra data so students can
    see that custom exceptions can carry useful business information, not just
    a plain error label.
    """

    def __init__(self, seat_code, paid_amount, required_amount):
        self.seat_code = seat_code
        self.paid_amount = paid_amount
        self.required_amount = required_amount
        self.short_amount = required_amount - paid_amount
        super().__init__(
            f"Seat {seat_code} needs {required_amount} TL. "
            f"Received: {paid_amount} TL. "
            f"Missing payment: {self.short_amount} TL."
        )


class ConcertTicketCounter:
    def __init__(self, event_name, seats):
        self.event_name = event_name
        self.seats = seats.copy()
        self.booked_seats = set()

    def book_ticket(self, seat_code, paid_amount):
        if seat_code not in self.seats:
            raise InvalidSeatError(f"Seat {seat_code} does not exist.")

        if seat_code in self.booked_seats:
            raise SeatAlreadyBookedError(
                f"Seat {seat_code} has already been booked."
            )

        seat_price = self.seats[seat_code]
        if paid_amount < seat_price:
            raise PaymentError(seat_code, paid_amount, seat_price)

        self.booked_seats.add(seat_code)
        change = paid_amount - seat_price
        return (
            f"Booking confirmed for {seat_code} at {self.event_name}. "
            f"Price: {seat_price} TL. Change: {change} TL."
        )

    def booking_status(self):
        total_seats = len(self.seats)
        booked_count = len(self.booked_seats)
        available_count = total_seats - booked_count

        lines = [
            "=" * 60,
            f"BOOKING STATUS: {self.event_name}",
            "=" * 60,
            f"Total seats: {total_seats}",
            f"Booked seats: {booked_count}",
            f"Available seats: {available_count}",
        ]

        if self.booked_seats:
            booked_list = ", ".join(sorted(self.booked_seats))
            lines.append(f"Sold seat codes: {booked_list}")
        else:
            lines.append("Sold seat codes: None")

        return "\n".join(lines)


def safe_booking(counter, seat_code, paid_amount):
    try:
        return counter.book_ticket(seat_code, paid_amount)
    except InvalidSeatError as error:
        return f"Booking failed: invalid seat. {error}"
    except SeatAlreadyBookedError as error:
        return f"Booking failed: seat already booked. {error}"
    except PaymentError as error:
        return (
            f"Booking failed: payment problem. "
            f"{error.seat_code} is short by {error.short_amount} TL "
            f"(paid {error.paid_amount} TL, required {error.required_amount} TL)."
        )


if __name__ == "__main__":
    seats = {"A1": 300, "A2": 300, "B1": 220}
    counter = ConcertTicketCounter("Spring Jazz Night", seats)

    print(safe_booking(counter, "A1", 300))
    print(safe_booking(counter, "A1", 300))
    print(safe_booking(counter, "B1", 150))
    print(safe_booking(counter, "C9", 500))
    print()
    print(counter.booking_status())
