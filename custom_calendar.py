from typing import Optional

_DAYS = {
    1: "Monday",
    2: "Tuesday",
    3: "Wednesday",
    4: "Thursday",
    5: "Friday",
    6: "Saturday",
    7: "Sunday",
}

_DAYS_REVERSE = {name.lower(): num for num, name in _DAYS.items()}


def day_from_number(day_number: int) -> Optional[str]:
    if not isinstance(day_number, int):
        return None
    return _DAYS.get(day_number)


def day_to_number(day: str) -> Optional[int]:
    if not isinstance(day, str):
        return None
    key = day.strip().lower()
    return _DAYS_REVERSE.get(key)
