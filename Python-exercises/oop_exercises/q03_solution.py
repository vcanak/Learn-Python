"""
SOLUTION 3: The Secure Bank
Three different approaches demonstrated.
"""

# ============================================================
# APPROACH 1: Classic with private attributes and @property
# ============================================================
class BankAccountV1:
    def __init__(self, owner, account_number, balance=0):
        self.owner = owner
        self.account_number = account_number
        self.__balance = balance
        self.__history = []

    @property
    def balance(self):
        return self.__balance

    @balance.setter
    def balance(self, value):
        raise AttributeError("Direct balance modification is not allowed!")

    @property
    def history(self):
        return self.__history.copy()

    @property
    def transaction_count(self):
        return len(self.__history)

    def deposit(self, amount):
        if amount <= 0:
            print(f"Invalid deposit amount: {amount}. Must be positive.")
            return False
        self.__balance += amount
        self.__history.append(f"Deposit: +{amount}")
        print(f"Deposited {amount}. New balance: {self.__balance}")
        return True

    def withdraw(self, amount):
        if amount <= 0:
            print(f"Invalid withdrawal amount: {amount}. Must be positive.")
            return False
        if amount > self.__balance:
            print(f"Insufficient funds! Balance: {self.__balance}, Requested: {amount}")
            return False
        self.__balance -= amount
        self.__history.append(f"Withdrawal: -{amount}")
        print(f"Withdrew {amount}. New balance: {self.__balance}")
        return True


# ============================================================
# APPROACH 2: Using single underscore convention + exceptions
# ============================================================
class BankAccountV2:
    def __init__(self, owner, account_number, balance=0):
        self.owner = owner
        self.account_number = account_number
        self._balance = balance
        self._history = []

    @property
    def balance(self):
        return self._balance

    @balance.setter
    def balance(self, value):
        raise AttributeError("Direct balance modification is not allowed!")

    @property
    def history(self):
        return list(self._history)

    @property
    def transaction_count(self):
        return len(self._history)

    def deposit(self, amount):
        if amount <= 0:
            raise ValueError(f"Deposit amount must be positive, got {amount}")
        self._balance += amount
        self._history.append(f"Deposit: +{amount}")

    def withdraw(self, amount):
        if amount <= 0:
            raise ValueError(f"Withdrawal amount must be positive, got {amount}")
        if amount > self._balance:
            raise ValueError(
                f"Insufficient funds! Balance: {self._balance}, Requested: {amount}"
            )
        self._balance -= amount
        self._history.append(f"Withdrawal: -{amount}")


# ============================================================
# APPROACH 3: Using __slots__ for memory efficiency + __str__
# ============================================================
class BankAccountV3:
    __slots__ = ("owner", "account_number", "_balance", "_history")

    def __init__(self, owner, account_number, balance=0):
        self.owner = owner
        self.account_number = account_number
        self._balance = balance
        self._history = []

    @property
    def balance(self):
        return self._balance

    @balance.setter
    def balance(self, value):
        raise AttributeError("Direct balance modification is not allowed!")

    @property
    def history(self):
        return self._history.copy()

    @property
    def transaction_count(self):
        return len(self._history)

    def deposit(self, amount):
        if amount <= 0:
            raise ValueError("Deposit must be positive.")
        self._balance += amount
        self._history.append(f"Deposit: +{amount}")

    def withdraw(self, amount):
        if amount <= 0:
            raise ValueError("Withdrawal must be positive.")
        if amount > self._balance:
            raise ValueError("Insufficient funds!")
        self._balance -= amount
        self._history.append(f"Withdrawal: -{amount}")

    def __str__(self):
        return (
            f"Account({self.account_number}) Owner: {self.owner} "
            f"Balance: {self._balance} Transactions: {self.transaction_count}"
        )

    def __repr__(self):
        return f"BankAccount('{self.owner}', '{self.account_number}', {self._balance})"


# ============================================================
# TEST
# ============================================================
if __name__ == "__main__":
    print("=== Approach 1: Classic Private Attributes ===")
    acc1 = BankAccountV1("Ece Yılmaz", "TR001")
    acc1.deposit(1000)
    acc1.deposit(500)
    acc1.withdraw(200)
    print(f"Balance: {acc1.balance}")
    print(f"Transactions: {acc1.transaction_count}")
    print(f"History: {acc1.history}")
    acc1.withdraw(5000)
    acc1.deposit(-100)
    try:
        acc1.balance = 999999
    except AttributeError as e:
        print(f"Caught: {e}")

    print("\n=== Approach 2: Exceptions ===")
    acc2 = BankAccountV2("Ali Demir", "TR002", 100)
    acc2.deposit(400)
    print(f"Balance: {acc2.balance}")
    try:
        acc2.withdraw(1000)
    except ValueError as e:
        print(f"Caught: {e}")
    try:
        acc2.deposit(-50)
    except ValueError as e:
        print(f"Caught: {e}")

    print("\n=== Approach 3: Slots + __str__ ===")
    acc3 = BankAccountV3("Zeynep Kara", "TR003")
    acc3.deposit(2000)
    acc3.withdraw(750)
    print(acc3)
    print(repr(acc3))
