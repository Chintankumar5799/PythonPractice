from abc import ABC, abstractmethod


# 1. Abstraction
class Account(ABC):
    def __init__(self, account_holder, balance, pin):
        self.account_holder = account_holder
        self._balance = balance  # protected attribute
        self.__pin = pin  # private attribute

    # Encapsulation: Getter for private __pin
    def get_pin(self):
        return self.__pin

    def set_pin(self, new_pin):
        if len(str(new_pin)) == 4:
            self.__pin = new_pin
            print("PIN updated successfully.")
        else:
            print("Invalid PIN. Must be 4 digits.")

    def show_balance(self):
        print(f"Account Balance for {self.account_holder}: ${self._balance}")

    # Abstract method
    @abstractmethod
    def withdraw(self, amount):
        pass


# 2. Inheritance + 3. Polymorphism
class SavingsAccount(Account):
    def __init__(self, account_holder, balance, pin):
        super().__init__(account_holder, balance, pin)
        self.interest_rate = 0.05

    def withdraw(self, amount):
        if self._balance >= amount:
            self._balance -= amount
            print(f"Savings: ${amount} withdrawn.")
        else:
            print("Savings: Insufficient balance.")


class CurrentAccount(Account):
    def __init__(self, account_holder, balance, pin, overdraft_limit):
        super().__init__(account_holder, balance, pin)
        self.overdraft_limit = overdraft_limit

    def withdraw(self, amount):
        if self._balance + self.overdraft_limit >= amount:
            self._balance -= amount
            print(f"Current: ${amount} withdrawn.")
        else:
            print("Current: Withdrawal exceeds overdraft limit.")


# 4. Class & Object Usage
def main():
    # Creating account objects
    acc1 = SavingsAccount("Alice", 1000, 1234)
    acc2 = CurrentAccount("Bob", 500, 5678, overdraft_limit=300)

    # Demonstrate polymorphism
    for acc in (acc1, acc2):
        acc.show_balance()
        acc.withdraw(700)
        acc.show_balance()
        print()

    # Encapsulation: Accessing private __pin
    print("Alice's PIN:", acc1.get_pin())  # Via getter
    acc1.set_pin(999)  # Invalid update
    acc1.set_pin(4321)  # Valid update

    # Accessing protected directly (not recommended)
    print("Direct access to protected _balance:", acc1._balance)

    # Trying to access private directly (will fail)
    try:
        print(acc1.__pin)  # ❌ Will raise AttributeError
    except AttributeError:
        print("Cannot access __pin directly. It's private.")

    # But can access it with name mangling (not recommended)
    print("Access __pin with name mangling:", acc1._Account__pin)


if __name__ == "__main__":
    main()
