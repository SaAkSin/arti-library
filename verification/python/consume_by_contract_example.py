from typing import Protocol


class ReceiptLabel(Protocol):
    def label(self) -> str:
        ...


class DeskLabel:
    def label(self) -> str:
        return "창구"


class LockerLabel:
    def label(self) -> str:
        return "보관함"


def display_tag(tag: ReceiptLabel) -> str:
    return "[" + tag.label() + "]"


print(display_tag(DeskLabel()) + display_tag(LockerLabel()))
