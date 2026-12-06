from abc import ABC, abstractmethod


class ReceiptSource(ABC):
    @abstractmethod
    def receipt(self) -> str:
        raise NotImplementedError


class CounterSource(ReceiptSource):
    pass


CounterSource()
