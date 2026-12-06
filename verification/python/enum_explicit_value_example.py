from enum import Enum


class ReceiptCode(Enum):
    DESK = "desk-v1"
    COUNTER = "desk-v1"
    LOCKER = "locker-v1"


print(ReceiptCode.DESK.value, ReceiptCode.COUNTER.value)
print(ReceiptCode.DESK is ReceiptCode.COUNTER, ReceiptCode.COUNTER.name)
print(" ".join(code.name for code in ReceiptCode))
