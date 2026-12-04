import numpy as np

from margin import X, Y, margin
from widest import widest


def test_wrong_line_is_negative():               # 한 점이라도 틀리면 마진은 음수
    assert margin(np.array([0.0, 1]), -2.5, X, Y) < 0


def test_widest_is_diagonal():                   # 가장 넓은 길은 45도 · 마진 1.5 / √2
    w, b, m = widest(X, Y)
    assert np.allclose(w, [2 ** -0.5, 2 ** -0.5]) and np.isclose(m, 1.5 / 2 ** 0.5)


def test_only_edge_points_matter():              # 먼 점을 옮겨도 길은 그대로
    far = X.copy()
    far[6] = [9, 9]
    assert np.isclose(widest(far, Y)[2], widest(X, Y)[2])
