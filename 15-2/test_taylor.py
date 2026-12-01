import math

from diff import forward
from hw import central, cube
from taylor import taylor_exp


def test_exp_converges():
    assert abs(taylor_exp(1.0, 12) - math.e) < 1e-8


def test_central_is_second_order():
    e1 = central(cube, 2.0, 0.01) - 12
    e2 = central(cube, 2.0, 0.001) - 12
    assert 90 < e1 / e2 < 110                    # h ÷ 10 → 차이 ÷ 100


def test_forward_is_first_order():
    e1 = forward(cube, 2.0, 0.01) - 12
    e2 = forward(cube, 2.0, 0.001) - 12
    assert 9 < e1 / e2 < 11                      # h ÷ 10 → 차이 ÷ 10
