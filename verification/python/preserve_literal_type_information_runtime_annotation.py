from typing import Final, Literal


def open_archive(mode: Literal["read", "append"]) -> str:
    return "모드 " + mode


fixed: Final = "read"
wide: str = "read"
print(open_archive(fixed))
print(wide)
print(open_archive(wide))
