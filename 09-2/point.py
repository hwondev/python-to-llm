from dataclasses import dataclass


@dataclass
class Point:
    x: float
    y: float


if __name__ == "__main__":
    p = Point(3, 4)
    print(p)
    print(p == Point(3, 4))
    print(p.x, p.y)
