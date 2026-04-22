"""
SOLUTION 14: The School Payment Desk

Why we need abstract classes here:
- The cashier system should work with many payment types through one shared
  interface.
- We want to force every real payment method to define how it pays and how
  it calculates its fee.

Purpose of this exercise:
- Show how abstract classes and polymorphism let us process different
  payment objects in one loop without special-case checks.

Simple analogy:
- Think of a cashier who accepts cards, bank transfers, and wallets. The
  cashier asks each method the same questions, but each one responds in its
  own way.

Three different approaches demonstrated.
"""
from abc import ABC, abstractmethod


# ============================================================
# APPROACH 1: Classic ABC with direct overrides
# ============================================================
# Why this approach:
# This is the most direct way to learn the pattern. The abstract parent
# defines the required behavior, and each concrete subclass fills in the
# payment-specific details.
# Analogy: one cashier desk with three payment buttons that all trigger
# different payment logic behind the scenes.
class PaymentMethodV1(ABC):
    def __init__(self, owner_name, method_name):
        self.owner_name = owner_name
        self.method_name = method_name

    @abstractmethod
    def pay(self, amount):
        pass

    @abstractmethod
    def processing_fee(self, amount):
        pass

    def total_charge(self, amount):
        return amount + self.processing_fee(amount)

    def receipt(self, amount):
        return (
            f"[{type(self).__name__}] {self.owner_name} paid {amount:g} TL "
            f"(Fee: {self.processing_fee(amount):.2f} TL, "
            f"Total: {self.total_charge(amount):.2f} TL)"
        )


class CreditCardPaymentV1(PaymentMethodV1):
    def __init__(self, owner_name, card_provider):
        super().__init__(owner_name, "Credit Card")
        self.card_provider = card_provider

    def pay(self, amount):
        return (
            f"{amount:g} TL charged to {self.card_provider} card "
            f"belonging to {self.owner_name}."
        )

    def processing_fee(self, amount):
        return amount * 0.03


class BankTransferPaymentV1(PaymentMethodV1):
    def __init__(self, owner_name, bank_name):
        super().__init__(owner_name, "Bank Transfer")
        self.bank_name = bank_name

    def pay(self, amount):
        return f"{amount:g} TL transferred from {self.bank_name} account of {self.owner_name}."

    def processing_fee(self, amount):
        return 12


class WalletPaymentV1(PaymentMethodV1):
    def __init__(self, owner_name, cashback_rate):
        super().__init__(owner_name, "Wallet")
        self.cashback_rate = cashback_rate

    def pay(self, amount):
        cashback = amount * self.cashback_rate
        return (
            f"{amount:g} TL paid from {self.owner_name}'s wallet. "
            f"Expected cashback: {cashback:.2f} TL."
        )

    def processing_fee(self, amount):
        return amount * 0.01


def payment_report_v1(methods, amount):
    print("=" * 50)
    print("PAYMENT REPORT")
    print("=" * 50)
    for method in methods:
        print(method.receipt(amount))
        print(f"  Action: {method.pay(amount)}")
        print()


# ============================================================
# APPROACH 2: ABC with validation and reusable formatting
# ============================================================
# Why this approach:
# Once the basic pattern is clear, we can keep the shared parent class more
# helpful by adding validation and a common description style.
# Analogy: the cashier desk now checks whether the payment amount is valid
# before any payment button is allowed to continue.
class PaymentMethodV2(ABC):
    def __init__(self, owner_name, method_name):
        self.owner_name = owner_name
        self.method_name = method_name

    def _validate_amount(self, amount):
        if amount <= 0:
            raise ValueError("Amount must be positive.")

    @abstractmethod
    def pay(self, amount):
        pass

    @abstractmethod
    def processing_fee(self, amount):
        pass

    def total_charge(self, amount):
        self._validate_amount(amount)
        return amount + self.processing_fee(amount)

    def receipt(self, amount):
        self._validate_amount(amount)
        return (
            f"[{self.method_name}] {self.owner_name} paid {amount:g} TL "
            f"(Fee: {self.processing_fee(amount):.2f} TL, "
            f"Total: {self.total_charge(amount):.2f} TL)"
        )


class CreditCardPaymentV2(PaymentMethodV2):
    def __init__(self, owner_name, card_provider):
        super().__init__(owner_name, "CreditCardPayment")
        self.card_provider = card_provider

    def pay(self, amount):
        self._validate_amount(amount)
        return f"Payment approved on {self.card_provider} card for {self.owner_name}."

    def processing_fee(self, amount):
        self._validate_amount(amount)
        return amount * 0.03


class BankTransferPaymentV2(PaymentMethodV2):
    def __init__(self, owner_name, bank_name):
        super().__init__(owner_name, "BankTransferPayment")
        self.bank_name = bank_name

    def pay(self, amount):
        self._validate_amount(amount)
        return f"Bank transfer request sent to {self.bank_name} for {self.owner_name}."

    def processing_fee(self, amount):
        self._validate_amount(amount)
        return 12


class WalletPaymentV2(PaymentMethodV2):
    def __init__(self, owner_name, cashback_rate):
        super().__init__(owner_name, "WalletPayment")
        self.cashback_rate = cashback_rate

    def pay(self, amount):
        self._validate_amount(amount)
        return (
            f"Wallet balance used for {self.owner_name}. "
            f"Cashback rate: {self.cashback_rate:.0%}."
        )

    def processing_fee(self, amount):
        self._validate_amount(amount)
        return amount * 0.01


def payment_report_v2(methods, amount):
    print("=" * 50)
    print("PAYMENT REPORT")
    print("=" * 50)
    for method in methods:
        print(method.receipt(amount))
        print(f"  Action: {method.pay(amount)}")
        print()


# ============================================================
# APPROACH 3: Abstract parent + intermediate percentage-fee class
# ============================================================
# Why this approach:
# Sometimes several subclasses share part of the abstract behavior. Here we
# create an intermediate class for percentage-based fee systems.
# Analogy: some payment methods use the same "percentage fee" rule, so they
# can share one small calculator before specializing further.
class PaymentMethodV3(ABC):
    def __init__(self, owner_name, method_name):
        self.owner_name = owner_name
        self.method_name = method_name

    @abstractmethod
    def pay(self, amount):
        pass

    @abstractmethod
    def processing_fee(self, amount):
        pass

    def total_charge(self, amount):
        return amount + self.processing_fee(amount)

    def receipt(self, amount):
        return (
            f"[{self.method_name}] {self.owner_name} paid {amount:g} TL "
            f"(Fee: {self.processing_fee(amount):.2f} TL, "
            f"Total: {self.total_charge(amount):.2f} TL)"
        )


class PercentageFeePaymentV3(PaymentMethodV3, ABC):
    @property
    @abstractmethod
    def fee_rate(self):
        pass

    def processing_fee(self, amount):
        return amount * self.fee_rate


class CreditCardPaymentV3(PercentageFeePaymentV3):
    def __init__(self, owner_name, card_provider):
        super().__init__(owner_name, "CreditCardPayment")
        self.card_provider = card_provider

    @property
    def fee_rate(self):
        return 0.03

    def pay(self, amount):
        return f"Credit card payment completed via {self.card_provider} for {self.owner_name}."


class WalletPaymentV3(PercentageFeePaymentV3):
    def __init__(self, owner_name, cashback_rate):
        super().__init__(owner_name, "WalletPayment")
        self.cashback_rate = cashback_rate

    @property
    def fee_rate(self):
        return 0.01

    def pay(self, amount):
        cashback = amount * self.cashback_rate
        return f"Wallet payment completed. Cashback for {self.owner_name}: {cashback:.2f} TL."


class BankTransferPaymentV3(PaymentMethodV3):
    def __init__(self, owner_name, bank_name):
        super().__init__(owner_name, "BankTransferPayment")
        self.bank_name = bank_name

    def pay(self, amount):
        return f"Transfer instruction sent to {self.bank_name} for {self.owner_name}."

    def processing_fee(self, amount):
        return 12


def payment_report_v3(methods, amount):
    print("=" * 50)
    print("PAYMENT REPORT")
    print("=" * 50)
    for method in methods:
        print(method.receipt(amount))
        print(f"  Action: {method.pay(amount)}")
        print()


# ============================================================
# TEST
# ============================================================
if __name__ == "__main__":
    print("=== Approach 1: Classic ABC ===")
    p1 = CreditCardPaymentV1("Ece", "Visa")
    p2 = BankTransferPaymentV1("Murat", "Ziraat Bankasi")
    p3 = WalletPaymentV1("Selin", 0.05)
    payment_report_v1([p1, p2, p3], 1200)
    print(p1.total_charge(1200))
    try:
        pm = PaymentMethodV1("Test", "Generic")
    except TypeError as e:
        print(f"Cannot create abstract payment method: {e}")

    print("\n=== Approach 2: Validation + Reusable Formatting ===")
    p4 = CreditCardPaymentV2("Leyla", "Mastercard")
    p5 = BankTransferPaymentV2("Ahmet", "Is Bankasi")
    p6 = WalletPaymentV2("Can", 0.03)
    payment_report_v2([p4, p5, p6], 850)
    try:
        print(p5.total_charge(-20))
    except ValueError as e:
        print(f"Error caught: {e}")

    print("\n=== Approach 3: Intermediate Percentage-Fee Class ===")
    p7 = CreditCardPaymentV3("Naz", "Troy")
    p8 = BankTransferPaymentV3("Burak", "Akbank")
    p9 = WalletPaymentV3("Asli", 0.04)
    payment_report_v3([p7, p8, p9], 1500)
    print(p9.total_charge(1500))
