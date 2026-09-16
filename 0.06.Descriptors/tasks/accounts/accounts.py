class Account:
    def __init__(self, owner: str, balance: float = 0) -> None:
        self.owner: str = owner
        self.balance: float = balance

        self.history: list[str] = []

    def deposit(self, amount: float) -> None:
        if amount <= 0:
            raise ValueError

        self.balance += amount
        self.history.append(f"+ {amount}")

    def can_withdraw(self, amount: float) -> bool:
        raise NotImplementedError

    def withdraw(self, amount: float) -> None:
        if amount <= 0:
            raise ValueError

        if not self.can_withdraw(amount=amount):
            raise ValueError

        self.balance -= amount
        self.history.append(f"- {amount}")

    def __lt__(self, other: object) -> bool:
        if not isinstance(other, Account):
            return False
        return self.balance < other.balance

    @staticmethod
    def total_balance(accounts: list[Account]) -> float:
        return sum(account.balance for account in accounts)


class SavingsAccount(Account):
    def can_withdraw(self, amount: float) -> bool:
        return self.balance - amount >= 0


class CheckingAccount(Account):
    def __init__(self, owner: str, balance: float = 0, overdraft: float = 0) -> None:
        self.overdraft = overdraft

        super().__init__(owner=owner, balance=balance)

    def can_withdraw(self, amount: float) -> bool:
        return self.balance - amount >= -self.overdraft


class FixedDepositAccount(SavingsAccount):
    def can_withdraw(self, amount: float) -> bool:
        return False
