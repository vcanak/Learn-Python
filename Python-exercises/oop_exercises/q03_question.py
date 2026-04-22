"""
QUESTION 3: The Secure Bank

Ece just got her first job as a junior developer at a local bank. Her
manager asked her to build a prototype for their new account system. The
bank is very strict about security — no one should be able to directly
change an account's balance from outside. Everything must go through
proper deposit and withdrawal methods.

Here's what the bank requires:

- Each account has an owner name, an account number, and a balance.
  Balance should NOT be directly accessible or changeable from outside
  the class. It should start at 0 if not specified.
- Deposits must be positive amounts. Reject zero or negative deposits.
- Withdrawals must be positive and cannot exceed the current balance.
- There should be a read-only property for balance so people can check
  it but not set it directly.
- The account should keep a transaction history — a list of strings like:
    "Deposit: +500"
    "Withdrawal: -200"
- There should be a property that returns the total number of transactions.
- Trying to set the balance directly (e.g., account.balance = 1000000)
  should raise an AttributeError with the message "Direct balance modification
  is not allowed!".

Create a BankAccount class that satisfies these security requirements.

Test with:
    acc = BankAccount("Ece Yılmaz", "TR001")
    acc.deposit(1000)
    acc.deposit(500)
    acc.withdraw(200)
    print(acc.balance)         # 1300
    print(acc.transaction_count)  # 3
    print(acc.history)         # list of transaction strings
    acc.withdraw(5000)         # should fail: insufficient funds
    acc.deposit(-100)          # should fail: invalid amount
    acc.balance = 999999       # should raise AttributeError

OOP Concepts: Encapsulation, private attributes, @property, setter validation
"""
