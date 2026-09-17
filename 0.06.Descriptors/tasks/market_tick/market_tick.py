class Tick:
    __slots__ = ("symbol", "price", "volume")

    def __init__(self, symbol: str, price: float, volume: int) -> None:
        self.symbol = symbol
        self.price = price
        self.volume = volume

    def __repr__(self) -> str:
        return f"Tick('{self.symbol}', {self.price}, {self.volume})"

    def __eq__(self, value: object) -> bool:
        if not isinstance(value, Tick):
            return False
        return self.__repr__() == value.__repr__()

    def notional(self) -> float:
        return self.price * self.volume

    @staticmethod
    def from_csv(line: str) -> Tick:
        symbol, price, volume = line.split(",")
        return Tick(symbol=symbol, price=float(price), volume=int(volume))


class TradeTick(Tick):
    __slots__ = ("side",)

    def __init__(self, symbol: str, price: float, volume: int, side: str) -> None:
        if side not in ("buy", "sell"):
            raise ValueError

        self.side = side
        super().__init__(symbol=symbol, price=price, volume=volume)

    def __repr__(self) -> str:
        return f"TradeTick('{self.symbol}', {self.price}, {self.volume}, '{self.side}')"

    def __eq__(self, value: object) -> bool:
        if not isinstance(value, TradeTick):
            return False
        return self.__repr__() == value.__repr__()

    def signed_volume(self) -> int:
        return -self.volume if self.side == "sell" else self.volume
