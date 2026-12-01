from grad import bowl, grad
from partial import g, partial


def test_partial_matches_hand():
    for x, y in ((1.0, 2.0), (-0.5, 3.0), (2.0, -1.0)):
        assert abs(partial(g, [x, y], 0) - (2 * x + 3 * y)) < 1e-6
        assert abs(partial(g, [x, y], 1) - (3 * x + 3 * y**2)) < 1e-6


def test_grad_of_bowl():
    gx, gy = grad(bowl, [2.0, -1.0])
    assert abs(gx - 4.0) < 1e-6 and abs(gy + 6.0) < 1e-6


def test_point_is_not_changed():
    p = [1.0, 2.0]
    partial(g, p, 0)
    assert p == [1.0, 2.0]
