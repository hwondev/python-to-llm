import numpy as np

from kkt import fit
from margin import X, Y
from report import load
from widest import widest
from xy import make_xy


def test_same_as_widest():                       # 라그랑주로 푼 길 = 방향을 돌려 찾은 길
    w, b, a = fit(X, Y)
    u, c, m = widest(X, Y)
    n = np.linalg.norm(w)
    assert np.isclose(1 / n, m) and np.allclose(w / n, u) and np.isclose(b / n, c)


def test_alpha_zero_off_edge():                  # 가장자리에서 먼 점의 승수는 0
    w, b, a = fit(X, Y)
    m = Y * (X @ w + b)
    assert np.all(a >= 0) and np.all(a[m > 1 + 1e-9] == 0)


def test_weekday_cut():                          # 특징 하나(평일 기온)도 같은 함수로 27.5
    Xc, cups = make_xy(load()[0], "americano")
    wd = Xc[:, 1] == 0
    w, b, a = fit(Xc[wd][:, :1], np.where(cups[wd] >= 50, 1, -1))
    assert np.isclose(-b / w[0], 27.5) and np.isclose(1 / abs(w[0]), 0.5)
