from abc import ABC, abstractmethod


class Shipment(ABC):
    @abstractmethod
    def destination(self):
        raise NotImplementedError

    def label(self):
        return "행선지: " + self.destination()


class PickupShipment(Shipment):
    def destination(self):
        return "서쪽 창고"


print(PickupShipment().label())
