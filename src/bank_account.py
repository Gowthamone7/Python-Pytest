class InsufficientFunds(Exception):
    """Raised when a withdrawal exceeds balance plus overdraft limit."""


class BankAccount:
    def __init__(self, owner: str, balance: float = 0.0,
                 overdraft_limit: float = 0.0):

        if owner is None or not str(owner).strip():
            raise ValueError("owner is required")

        if balance < 0:
            raise ValueError("opening balance cannot be negative")

        if overdraft_limit < 0:
            raise ValueError("overdraft limit cannot be negative")

        self.owner = str(owner).strip()
        self._balance = float(balance)
        self.overdraft_limit = float(overdraft_limit)
        self._history: list[tuple[str, float]] = []

    @property
    def balance(self) -> float:
        return self._balance

    def deposit(self, amount: float) -> float:
        if amount <= 0:
            raise ValueError("deposit amount must be positive")

        self._balance += amount
        self._history.append(("deposit", float(amount)))
        return self._balance

    def withdraw(self, amount: float) -> float:
        if amount <= 0:
            raise ValueError("withdrawal amount must be positive")

        if amount > self._balance + self.overdraft_limit:
            raise InsufficientFunds(
                f"cannot withdraw {amount}: available "
                f"{self._balance + self.overdraft_limit}"
            )

        self._balance -= amount
        self._history.append(("withdraw", float(amount)))
        return self._balance

    def transfer_to(self, other: "BankAccount", amount: float) -> None:
        if other is self:
            raise ValueError("cannot transfer to the same account")

        self.withdraw(amount)
        other.deposit(amount)

    def apply_interest(self, rate: float) -> float:
        """Apply interest. Negative balances are never charged interest."""

        if rate < 0:
            raise ValueError("rate cannot be negative")

        if self._balance <= 0:
            return self._balance

        self._balance = round(self._balance * (1 + rate), 2)
        self._history.append(("interest", float(rate)))
        return self._balance

    def history(self) -> list[tuple[str, float]]:
        return list(self._history)