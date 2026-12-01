from deriv import derivative
from hw import f


def test_move_x():
    assert abs(derivative(lambda x: f(x, 3.0), 2.0) - 12.0) < 1e-6


def test_move_y():
    assert abs(derivative(lambda y: f(2.0, y), 3.0) - 4.0) < 1e-6
