from typing import TypeVar

T = TypeVar("T")


def wrap_reading(payload: T) -> T:
    return payload


print(wrap_reading(4) + 3)
print(wrap_reading("north").upper())
