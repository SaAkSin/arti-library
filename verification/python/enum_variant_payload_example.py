from dataclasses import dataclass


@dataclass(frozen=True)
class DeskReceipt:
    counter: int


@dataclass(frozen=True)
class LockerReceipt:
    pin: str


Receipt = DeskReceipt | LockerReceipt


def describe(receipt: Receipt) -> str:
    if isinstance(receipt, DeskReceipt):
        return f"창구 {receipt.counter}"
    return f"보관함 {receipt.pin}"


print(describe(DeskReceipt(4)), describe(LockerReceipt("L7")))
