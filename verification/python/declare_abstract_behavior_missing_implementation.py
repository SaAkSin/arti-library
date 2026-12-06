from abc import ABC, abstractmethod


class Route(ABC):
    @abstractmethod
    def destination(self):
        raise NotImplementedError


class LocalRoute(Route):
    pass


LocalRoute()
