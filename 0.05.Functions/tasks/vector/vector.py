class Vector:
    def __init__(self, x: float, y: float) -> None:
        self.x: float = x
        self.y: float = y

    def length(self) -> float:
        return float((self.x**2 + self.y**2) ** 0.5)

    def plus(self, other: Vector) -> Vector:
        return Vector(self.x + other.x, self.y + other.y)

    def __eq__(self, value: object) -> bool:
        if not isinstance(value, Vector):
            return False
        return self.x == value.x and self.y == value.y

    def __hash__(self) -> int:
        return hash(self.x) * hash(self.y)
