import numpy as np

from compare import rmse
from models import Pipe
from poly import Powers
from report import load
from ridge import Ridge, fit_ridge
from xy import make_xy


def test_best_lam_20days():                      # ① 20일 · 7차 → λ 3이 가장 좋아요
    X, y = make_xy(load()[0], "americano")
    tr = np.arange(len(y)) < 20
    err = {lam: rmse(Pipe(Powers(7), Ridge(lam)).fit(X[tr], y[tr]).predict(X[~tr]), y[~tr])
           for lam in (0, 1, 3, 10)}
    assert min(err, key=err.get) == 3


def test_three_points_lam2():                    # ② 손으로 푼 답 — 기울기 1 · 절편 2
    A = np.array([[1.0, 1], [2, 1], [3, 1]])
    assert np.allclose(fit_ridge(A, np.array([2.0, 4, 6]), 2), [1, 2])
