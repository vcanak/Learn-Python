"""
QUESTION 14: The School Payment Desk

At a private language school, students can pay their course balance in
different ways. The accountant, Aylin, wants every payment method to follow
the same interface so the cashier system can work with all of them through
one list. She also wants the program to prevent anyone from creating a
generic payment method directly, because only real payment types should be
used.

Here's what Aylin needs:

- An abstract base class called PaymentMethod with:
    - owner_name
    - method_name
- Every payment method MUST implement:
    - pay(amount) -> returns a string describing the payment
    - processing_fee(amount) -> returns the fee for that payment
- The base class should have:
    - total_charge(amount) -> amount + processing_fee(amount)
    - receipt(amount) -> returns:
      "[CreditCardPayment] Ece paid 1200 TL (Fee: 36.00 TL, Total: 1236.00 TL)"
- A CreditCardPayment subclass with an extra card_provider attribute.
  Its processing fee should be 3% of the amount.
- A BankTransferPayment subclass with an extra bank_name attribute.
  Its processing fee should be 12 TL flat.
- A WalletPayment subclass with an extra cashback_rate attribute.
  Its processing fee should be 1% of the amount.
- Write a function payment_report(methods, amount) that takes a list of
  payment methods and prints each receipt and pay() result.

Create the abstract base class and the three concrete payment classes.

Test with:
    p1 = CreditCardPayment("Ece", "Visa")
    p2 = BankTransferPayment("Murat", "Ziraat Bankasi")
    p3 = WalletPayment("Selin", 0.05)

    payment_report([p1, p2, p3], 1200)
    print(p1.total_charge(1200))

    # This should raise TypeError:
    # pm = PaymentMethod("Test", "Generic")

OOP Concepts: Abstract Base Classes (ABC), @abstractmethod, polymorphism, shared interfaces
"""
