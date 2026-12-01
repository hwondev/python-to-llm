import numpy as np
from hw import top_direction


def points(shift):
    rng = np.random.default_rng(0)
    t = rng.normal(size=200)
    return np.outer(t, [1, 2]) + rng.normal(scale=0.1, size=(200, 2)) + shift


def test_line_direction():
    d = top_direction(points([3, -1]))
    assert abs(d @ [1, 2]) / np.sqrt(5) > 0.99


def test_shift_does_not_matter():
    a = top_direction(points([0, 0]))
    b = top_direction(points([100, 100]))
    assert np.allclose(abs(a), abs(b))
