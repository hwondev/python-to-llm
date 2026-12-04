import numpy as np

from margin import X, Y
from report import load
from widest import widest
from xy import make_xy


def test_weekend_no_street():                    # ① 양쪽 끝이 엇갈려 폭이 음수
    Xc, cups = make_xy(load()[0], "americano")
    we = Xc[:, 1] == 1
    t, y = Xc[we, 0], np.where(cups[we] >= 50, 1, -1)
    assert t[y == 1].min() - t[y == -1].max() < 0


def test_extra_point():                          # ② (2, 2)를 더하면 마진 1 / √2
    w, b, m = widest(np.vstack([X, [2, 2]]), np.append(Y, -1))
    assert np.isclose(m, 2 ** -0.5) and np.allclose(w, [2 ** -0.5, 2 ** -0.5])
