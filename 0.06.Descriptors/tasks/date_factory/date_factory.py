class Date:
    def __init__(self, day: int, month: int, year: int) -> None:
        if not 1 <= day <= 31:
            raise ValueError
        if not 1 <= month <= 12:
            raise ValueError

        self.day = day
        self.month = month
        self.year = year

    def __str__(self) -> str:
        return f"""{("0" + str(self.day))[-2:]}.\
{("0" + str(self.month))[-2:]}.\
{("0000" + str(self.year))[-4:]}"""

    def __repr__(self) -> str:
        return f"""
            Date(day={self.day}, month={self.month}, year={self.year})
        """

    def __eq__(self, value: object) -> bool:
        if not isinstance(value, Date):
            return False
        return (self.day, self.month, self.year) == (value.day, value.month, value.year)

    def __lt__(self, value: object) -> bool:
        if not isinstance(value, Date):
            return False
        return (self.year, self.month, self.day) < (value.year, value.month, value.day)

    def __hash__(self) -> int:
        return hash((self.day, self.month, self.year))

    @staticmethod
    def from_iso(text: str) -> Date:
        year, month, day = map(int, text.split("-"))
        return Date(day=day, month=month, year=year)

    @staticmethod
    def from_american(text: str) -> Date:
        month, day, year = map(int, text.split("/"))
        return Date(day=day, month=month, year=year)

    def to_iso(self) -> str:
        return f"""{("0000" + str(self.year))[-4:]}-\
{("0" + str(self.month))[-2:]}-\
{("0" + str(self.day))[-2:]}"""
