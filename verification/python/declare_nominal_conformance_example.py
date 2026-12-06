from abc import ABC, abstractmethod


class ReceiptSource(ABC):
    @abstractmethod
    def receipt(self) -> str:
        raise NotImplementedError


class CounterSource(ReceiptSource):
    def receipt(self) -> str:
        return "창구 영수증"


class AnotherSource:
    def receipt(self) -> str:
        return "다른 영수증"


counter = CounterSource()
print(counter.receipt(), isinstance(counter, ReceiptSource))
print(isinstance(AnotherSource(), ReceiptSource))
