import numpy as np

from kkt import fit
from ksvm import fit as kfit, poly
from ring import R, Ry


def test_lift_extra_point():                     # ① 마진 √2 · 경계 −1.56 · 2.56
    x = np.array([-3.0, -2, -1, 0, 1, 2, 3, 4])
    y = np.array([1, 1, -1, -1, -1, -1, 1, 1])
    w, b, a = fit(np.column_stack([x, x ** 2]), y)
    assert np.isclose(1 / np.linalg.norm(w), 2 ** 0.5)
    assert np.allclose(np.sort(np.roots([w[1], w[0], b])), [-1.56, 2.56], atol=0.01)


def test_cubic_ring():                           # ② 삼차 커널 → 승수 있는 점 7개
    a, b = kfit(poly(R, R, p=3), Ry)
    assert np.sum(a > 1e-9) == 7
