import numpy as np

from boost import Boost, weak
from report import load
from xy import make_xy


def data():
    X, cups = make_xy(load()[0], "americano")
    return X, 2 * (cups >= 50) - 1


def test_wrong_weight_always_half():             # ① 여덟 라운드 모두 틀린 날 무게 0.50
    X, y = data()
    w = np.full(len(y), 1 / len(y))
    for _ in range(8):
        err, j, c, s = weak(X, y, w)
        h = np.where(X[:, j] >= c, s, -s)
        w = w * np.exp(-0.5 * np.log((1 - err) / err) * y * h)
        w = w / w.sum()
        assert np.isclose(w[h != y].sum(), 0.5)


def test_two_days():                             # ② 27도 주말 1.58 · 26.5도 평일 −0.82
    X, y = data()
    s = Boost(3).fit(X, (y + 1) / 2).score(np.array([[27.0, 1], [26.5, 0]]))
    assert np.allclose(s, [1.58, -0.82], atol=0.01)
