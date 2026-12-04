import numpy as np

from cv import cv_rmse
from linreg import fit, predict
from report import load
from score import r2
from xy import make_xy

t, _ = load()


def test_weekend_helps_for_every_k():            # 묶음 3개든 10개든 주말을 넣으면 나아요
    for k in (3, 10):
        for m in np.unique(t["menu"]):
            X, y = make_xy(t, m)
            assert cv_rmse(X, y, k).mean() < cv_rmse(X[:, :1], y, k).mean()


def test_one_small_test_cannot_tell():           # 뒤 20일 시험 R²로는 두 모델이 거의 같아요
    X, y = make_xy(t, "americano")
    tr = np.arange(len(y)) < 40
    s = [r2(predict(fit(F[tr], y[tr]), F[~tr]), y[~tr]) for F in (X[:, :1], X)]
    assert abs(s[0] - s[1]) < 0.01
