from enum import Enum
from typing import assert_never


class Light(Enum):
    RED = "red"
    YELLOW = "yellow"


def next_light(light: Light) -> Light:
    match light:
        case Light.RED:
            return Light.YELLOW
        case _:
            assert_never(light)


print("빠진 경우가 있어도 실행은 시작됨")
print(next_light(Light.RED).name)
print(next_light(Light.YELLOW).name)
