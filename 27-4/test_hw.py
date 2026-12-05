import math
from value import Value


def test_x2_two():                               # x2 2 → w2.grad가 0이 아니에요
    x1, x2 = Value(1.5), Value(2.0)
    w1, w2, b = Value(0.8), Value(-1.2), Value(-0.4)
    o = (x1 * w1 + x2 * w2 + b).tanh()
    o.backward()
    assert round(w2.grad, 4) == 0.3011
    assert math.isclose(b.grad, 1 - o.data ** 2)


def test_exp():                                  # exp의 grad = 자기 자신
    a = Value(1.0)
    y = a.exp()
    y.backward()
    assert math.isclose(a.grad, math.e)
