class Registry:
    created: int = 0

    def __init__(self, name: str) -> None:
        self.name: str = name
        Registry.created += 1
        self.items: list[str] = []

    def add(self, item: str) -> None:
        self.items.append(item)

    def describe(self) -> str:
        return f"{self.name}: {len(self.items)} элементов"
