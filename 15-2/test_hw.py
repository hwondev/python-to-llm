import math

from diff import forward
from hw import central, cube


def test_central_beats_forward():
    assert abs(central(cube, 2.0, 0.1) - 12) < abs(forward(cube, 2.0, 0.1) - 12)


def test_sin():
    assert abs(central(math.sin, 0.5) - math.cos(0.5)) < 1e-8
