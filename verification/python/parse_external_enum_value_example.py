from enum import Enum


class ReceiptCode(Enum):
    DESK = "desk-v1"
    LOCKER = "locker-v1"


def by_value(raw):
    try:
        return ReceiptCode(raw).name
    except ValueError:
        return "알 수 없음"


def by_name(raw):
    try:
        return ReceiptCode[raw].value
    except KeyError:
        return "알 수 없음"


print(by_value("desk-v1"), by_value("DESK"), by_value("unknown"))
print(by_name("DESK"), by_name("desk-v1"), by_name("UNKNOWN"))
