import numpy as np

from kkt import fit
from margin import X, Y


def test_two_points():                           # ① (0, 0) · (4, 2) → 마진 √20 / 2
    d = np.array([4.0, 2.0])
    w = 2 / (d @ d) * d
    assert np.allclose(w, [0.4, 0.2]) and np.isclose(1 / np.linalg.norm(w), 5 ** 0.5)


def test_drop_point():                           # ② (3, 3)을 지우면 마진 1.118
    w, b, a = fit(np.delete(X, 4, axis=0), np.delete(Y, 4))
    assert np.allclose(w, [0.8, 0.4]) and np.isclose(b, -3.0)
