import numpy as np

from boost import Boost, weak
from report import load
from xy import make_xy

X1 = np.array([[1.0], [2], [3]])
Y1 = np.array([1, -1, 1])


def test_weight_moves_cut():                     # 무거운 날을 맞히는 자리로 옮겨요
    assert weak(X1, Y1, np.full(3, 1 / 3))[2] == 1.5
    assert weak(X1, Y1, np.array([0.1, 0.1, 0.8]))[2] == 2.5


def test_more_stumps_fit_better():               # 그루터기를 더하면 배운 날을 더 맞혀요
    X, cups = make_xy(load()[0], "americano")
    y = (cups >= 50).astype(float)
    one = (Boost(1).fit(X, y).predict(X) == y).mean()
    ten = (Boost(10).fit(X, y).predict(X) == y).mean()
    assert ten > one


def test_proba_between():                        # 확률은 0과 1 사이
    X = np.array([[20.0, 0], [20, 1], [30, 0], [30, 1]])
    p = Boost(3).fit(X, np.array([0.0, 0, 0, 1])).proba(X)
    assert ((p > 0) & (p < 1)).all()
