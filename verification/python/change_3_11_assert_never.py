from typing import assert_never


def check(value: int) -> str:
    match value:
        case int():
            return "정수"
        case _:
            assert_never(value)


print(check(1))
