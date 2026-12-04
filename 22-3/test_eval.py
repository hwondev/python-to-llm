import numpy as np

from cv import cv_rmse, folds
from linreg import fit
from report import load
from resid import residuals
from score import r2
from xy import make_xy

t, _ = load()


def test_r2_edges():                             # 다 맞히면 1, 평균만 쓰면 0
    y = np.array([3.0, 5.0, 10.0])
    assert r2(y, y) == 1 and r2(np.full(3, y.mean()), y) == 0


def test_residuals_balance():                    # 넣은 특징 쪽으로는 잔차 평균이 0
    X, y = make_xy(t, "latte")
    r = residuals(fit(X, y), X, y)
    assert abs(r.mean()) < 1e-9 and abs(r[X[:, 1] == 1].mean()) < 1e-9


def test_folds_cover_each_day_once():            # 60일이 묶음 5개에 12일씩
    assert np.bincount(folds(60, 5)).tolist() == [12] * 5


def test_weekend_helps_every_menu():             # 묶음 5개 평균으로 보면 세 메뉴 모두 나아져요
    for m in np.unique(t["menu"]):
        X, y = make_xy(t, m)
        assert cv_rmse(X, y).mean() < cv_rmse(X[:, :1], y).mean()
