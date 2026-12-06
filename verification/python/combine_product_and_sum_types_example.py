from dataclasses import dataclass


@dataclass(frozen=True)
class Pickup:
    branch: str
    locker: int


@dataclass(frozen=True)
class Delivery:
    street: str
    floor: int


def destination(route: Pickup | Delivery) -> str:
    if isinstance(route, Pickup):
        return f"{route.branch}/{route.locker}"
    return f"{route.street}/{route.floor}"


print(destination(Pickup("서관", 7)), destination(Delivery("북로", 2)))
