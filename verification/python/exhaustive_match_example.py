from enum import Enum
from typing import assert_never


class Light(Enum):
    RED = "red"
    YELLOW = "yellow"
    GREEN = "green"


def next_light(light: Light) -> Light:
    match light:
        case Light.RED:
            return Light.GREEN
        case Light.GREEN:
            return Light.YELLOW
        case Light.YELLOW:
            return Light.RED
        case _:
            assert_never(light)


for light in Light:
    print(light.name, "->", next_light(light).name)
