import math

from deriv import derivative
from diff import central


def test_central_is_close():
    for f, df in ((math.sin, math.cos), (math.exp, math.exp)):
        for x in (-1.0, 0.5, 2.0):
            assert abs(derivative(f, x) - df(x)) < 1e-9


def test_forward_is_close_enough():
    assert abs(derivative(math.sin, 1.0, "forward") - math.cos(1.0)) < 1e-7


def test_big_x_needs_big_step():
    assert central(math.sqrt, 1e12) == 0.0
    assert abs(derivative(math.sqrt, 1e12) - 5e-7) < 1e-17
