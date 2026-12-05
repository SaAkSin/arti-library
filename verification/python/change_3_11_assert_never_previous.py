from typing import NoReturn


def assert_never(value: NoReturn) -> NoReturn:
    raise AssertionError(f"처리하지 않은 값: {value!r}")


try:
    assert_never("blue")  # type: ignore[arg-type]
except AssertionError as error:
    print(error)
