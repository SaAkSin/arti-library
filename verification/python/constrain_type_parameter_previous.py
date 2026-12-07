from typing import Protocol, TypeVar


class HasWeight(Protocol):
    def weight(self) -> int:
        ...


class Package:
    def weight(self) -> int:
        return 4


T = TypeVar("T", bound=HasWeight)


def shipping_weight(item: T) -> int:
    return item.weight()


print(shipping_weight(Package()))
