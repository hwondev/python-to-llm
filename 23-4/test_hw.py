import numpy as np

from cvpick import cv_table, one_se, poly
from report import load
from xy import make_xy


def test_tea_picks():                            # ① tea → 가장 작은 6차 · 규칙 5차
    X, y = make_xy(load()[0], "tea")
    tab = cv_table({d: poly(d) for d in range(1, 8)}, X[:48], y[:48])
    assert one_se(tab) == (6, 5)


def test_standard_error():                       # ② 표준오차 0.5 · 3.4는 선 안
    e = np.array([2.0, 4, 2, 4])
    se = e.std() / np.sqrt(4)
    assert se == 0.5 and 3.4 <= e.mean() + se
