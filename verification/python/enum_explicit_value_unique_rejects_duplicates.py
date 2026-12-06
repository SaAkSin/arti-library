from enum import Enum, unique


@unique
class ReceiptCode(Enum):
    DESK = "desk-v1"
    COUNTER = "desk-v1"
