from datetime import date, datetime, timedelta

# Полночь: время, которое приписывается дате, когда её приводят к datetime.
MIDNIGHT = datetime.min.time()


def check(moment: object) -> None:
    if not isinstance(moment, date):
        raise TypeError
    if isinstance(moment, datetime) and moment.utcoffset() is not None:
        raise ValueError


def is_datetime(moment: object) -> bool:
    check(moment)
    return isinstance(moment, datetime)


def is_date(moment: object) -> bool:
    check(moment)
    return not isinstance(moment, datetime)


def as_datetime(moment: date) -> datetime:
    check(moment)
    if isinstance(moment, datetime):
        return moment
    return datetime.combine(moment, MIDNIGHT)


def as_date(moment: date) -> date:
    check(moment)
    if isinstance(moment, datetime):
        return moment.date()
    return moment


def same_day(first: date, second: date) -> bool:
    return as_date(first) == as_date(second)


def order(moments: list[date]) -> list[date]:
    return sorted(moments, key=as_datetime)


def between(first: date, second: date) -> timedelta:
    return as_datetime(second) - as_datetime(first)
