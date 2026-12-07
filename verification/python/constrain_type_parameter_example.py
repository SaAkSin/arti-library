from typing import Protocol


class HasWeight(Protocol):
    def weight(self) -> int:
        ...


class Package:
    def weight(self) -> int:
        return 4


def shipping_weight[T: HasWeight](item: T) -> int:
    return item.weight()


print(shipping_weight(Package()))
