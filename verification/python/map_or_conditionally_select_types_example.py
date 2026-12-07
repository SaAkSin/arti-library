from typing import overload


@overload
def to_wire(sample: int) -> list[int]:
    ...


@overload
def to_wire(sample: str) -> str:
    ...


def to_wire(sample: int | str) -> list[int] | str:
    if isinstance(sample, int):
        return [sample]
    return sample.upper()


print(len(to_wire(21)))
print(to_wire("closed").lower())
