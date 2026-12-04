import numpy as np

from impurity import gain
from question import best_cut
from report import load
from xy import make_xy


def test_temp_wins_55():                         # ① 55잔 — 기온 질문이 주말 질문을 이겨요
    X, cups = make_xy(load()[0], "americano")
    y = (cups >= 55).astype(float)
    assert best_cut(X[:, 0], y)[1] > gain(y, X[:, 1] == 1)


def test_b_wins():                               # ② 고르게 나눈 A보다 B의 이득이 커요
    y = np.array([1.0, 1, 1, 1, 0, 0, 0, 0])
    a = np.array([1, 1, 1, 0, 1, 0, 0, 0], bool)
    b = np.array([1, 1, 0, 0, 0, 0, 0, 0], bool)
    assert round(gain(y, a), 3) == 0.189 and round(gain(y, b), 3) == 0.311
