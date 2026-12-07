from typing import TypeVar

T = TypeVar("T")


class Thermometer:
    def unit(self) -> str:
        return "°C"


class Barometer:
    def unit(self) -> str:
        return "hPa"


def make_source(kind: type[T]) -> T:
    return kind()


print(make_source(Thermometer).unit())
print(make_source(Barometer).unit())
