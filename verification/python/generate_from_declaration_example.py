from dataclasses import dataclass


@dataclass
class Station:
    room: str
    limit: int = 2


station = Station("B")
print("생성:", station.room, station.limit)
print("필드 비교:", station == Station("B", 2))
