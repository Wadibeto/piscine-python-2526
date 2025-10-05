from typing import Dict


def create_person(first_name: str, last_name: str, age: int, gender: str, *, size: float = 1.83, job: str = "taxidermist") -> Dict[str, object]:
    return {
        'first_name': first_name,
        'last_name': last_name,
        'age': age,
        'gender': gender,
        'size': size,
        'job': job,
    }
