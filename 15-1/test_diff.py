import math

from diff import forward


def test_square():
    assert abs(forward(lambda x: x**2, 3.0) - 6) < 1e-4


def test_sin():
    assert abs(forward(math.sin, 0.5) - math.cos(0.5)) < 1e-4


def test_smaller_h_is_better():
    errs = [abs(forward(lambda x: x**3, 2.0, h) - 12) for h in (0.1, 0.01, 0.001)]
    assert errs[0] > errs[1] > errs[2]
