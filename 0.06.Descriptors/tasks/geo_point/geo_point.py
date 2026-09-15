from dataclasses import dataclass
from math import asin, cos, radians, sin


@dataclass(frozen=True)
class GeoPoint:
    latitude: float
    longitude: float

    def __post_init__(self) -> None:
        if not -90 <= self.latitude <= 90:
            raise ValueError
        if not -180 <= self.longitude <= 180:
            raise ValueError

    def distance_to(self, other: GeoPoint) -> float:
        latitude_rad = radians(self.latitude)
        longitude_rad = radians(self.longitude)

        latitude_rad_other = radians(other.latitude)
        longitude_rad_other = radians(other.longitude)

        a = sin((latitude_rad - latitude_rad_other) / 2) ** 2 + cos(latitude_rad) * cos(
            latitude_rad_other
        ) * (sin((longitude_rad - longitude_rad_other) / 2) ** 2)
        d = 2 * 6371 * asin(a**0.5)

        return d

    def __eq__(self, other: object) -> bool:
        if not isinstance(other, GeoPoint):
            return False
        return (self.latitude, self.longitude) == (other.latitude, other.longitude)

    def __lt__(self, other: object) -> bool:
        if not isinstance(other, GeoPoint):
            return False
        return (self.latitude, self.longitude) < (other.latitude, other.longitude)

    def __hash__(self) -> int:
        return hash((self.latitude, self.longitude))
