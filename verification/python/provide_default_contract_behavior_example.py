from typing import Protocol


class ReceiptLabel(Protocol):
    def location(self) -> str:
        ...

    def label(self) -> str:
        return "수령: " + self.location()


class DeskLabel(ReceiptLabel):
    def location(self) -> str:
        return "창구"


class LockerLabel(ReceiptLabel):
    def location(self) -> str:
        return "보관함"

    def label(self) -> str:
        return "비대면: " + self.location()


print(DeskLabel().label(), LockerLabel().label())
