from typing import Protocol


class Labelled(Protocol):
    def label(self) -> str:
        ...


class Priced(Protocol):
    def cents(self) -> int:
        ...


class Listing(Labelled, Priced, Protocol):
    pass


class Coffee:
    def label(self) -> str:
        return "원두"

    def cents(self) -> int:
        return 500


def describe(label: str | int) -> str:
    return str(label)


def pack(item: Listing) -> str:
    return "{} {}".format(item.label(), item.cents())


print(describe(500))
print(pack(Coffee()))
