from typing import Protocol, runtime_checkable


@runtime_checkable
class ReceiptLabel(Protocol):
    def label(self) -> str:
        ...


class CounterTag:
    def label(self) -> str:
        return "창구"


class NumericTag:
    def label(self) -> int:
        return 42


def display_tag(tag: ReceiptLabel) -> str:
    return "[" + tag.label() + "]"


print(display_tag(CounterTag()))
print(isinstance(CounterTag(), ReceiptLabel))
print(isinstance(NumericTag(), ReceiptLabel))
print(isinstance(object(), ReceiptLabel))
