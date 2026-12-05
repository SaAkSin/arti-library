from dataclasses import dataclass


@dataclass
class Point:
    x: int
    y: int


for point in [Point(0, 5), Point(3, 4)]:
    match point:
        case Point(x=0, y=y):
            print(f"y축 위, y={y}")
        case Point(x=x, y=y):
            print(f"x={x}, y={y}")
