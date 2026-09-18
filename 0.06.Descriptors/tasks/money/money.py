class Money:
    def __init__(self, amount: int, currency: str) -> None:
        self.amount: int = amount
        self.currency: str = currency

    def __repr__(self) -> str:
        return f"Money({self.amount}, '{self.currency}')"

    def __str__(self) -> str:
        return (
            f"{'-' if self.amount < 0 else ''}"
            f"{abs(self.amount) // 100}.{('00' + str(abs(self.amount) % 100))[-2:]}"
            f" {self.currency}"
        )

    def __eq__(self, value: object) -> bool:
        if not isinstance(value, Money):
            return NotImplemented
        if self.currency != value.currency:
            return False
        return self.amount == value.amount

    def __lt__(self, other: object) -> bool:
        if not isinstance(other, Money):
            return NotImplemented
        if self.currency != other.currency:
            return NotImplemented
        return self.amount < other.amount

    def __add__(self, other: object) -> Money:
        if not isinstance(other, Money):
            return NotImplemented
        if self.currency != other.currency:
            return NotImplemented
        return Money(self.amount + other.amount, self.currency)

    def __sub__(self, other: object) -> Money:
        if not isinstance(other, Money):
            return NotImplemented
        if self.currency != other.currency:
            return NotImplemented
        return Money(self.amount - other.amount, self.currency)

    def __iadd__(self, other: object) -> Money:
        if not isinstance(other, Money):
            return NotImplemented
        if self.currency != other.currency:
            return NotImplemented
        self.amount += other.amount
        return self

    def __mul__(self, other: object) -> Money:
        if not isinstance(other, int):
            return NotImplemented
        return Money(self.amount * other, self.currency)

    def __rmul__(self, other: object) -> Money:
        if not isinstance(other, int):
            return NotImplemented
        return Money(other * self.amount, self.currency)

    def __imul__(self, other: object) -> Money:
        if not isinstance(other, int):
            return NotImplemented
        self.amount *= other
        return self

    def __neg__(self) -> Money:
        return Money(-self.amount, self.currency)

    def __abs__(self) -> Money:
        return Money(abs(self.amount), self.currency)

    def __bool__(self) -> bool:
        return not self.amount == 0

    def __hash__(self) -> int:
        return hash(self.amount)
