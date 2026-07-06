class InsufficientBalanceError(Exception):
    pass
class BankAccount:
    def __init__(self, owner, balance=0):
        self.owner = owner
        self.balance = balance
    def deposit(self, amount):
        if amount <= 0:
            raise ValueError("Deposit amount must be positive")
            self.balance += amount
    def withdraw(self, amount):
        if amount <= 0:
            raise ValueError("Withdrawal amount must be positive")
        if amount > self.balance:
            raise InsufficientBalanceError(
            f"Cannot withdraw {amount}, balance is only {self.balance}")
        self.balance -= amount


if __name__ == "__main__":
    acc = BankAccount("Harry", balance=500)
    acc.deposit(200)
    print(f"Balance after deposit: {acc.balance}")
    try:
        acc.withdraw(10000) # more than balance -> triggers custom exception
    except InsufficientBalanceError as e:
        print(f"Transaction failed: {e}")
acc.withdraw(300)
print(f"Balance after withdrawal: {acc.balance}")
