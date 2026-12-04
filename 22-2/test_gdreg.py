import numpy as np

from gdreg import gd, grad, mse
from linreg import add_ones, fit
from report import load
from scale import standardize, unscale
from xy import make_xy

t, _ = load()


def test_grad_matches_small_steps():             # 기울기 = 조금 움직일 때 손실이 바뀌는 비율
    X, y = make_xy(t, "latte")
    A, c, h = add_ones(X), np.array([1.0, 2.0, 3.0]), 1e-6
    num = [(mse(c + h * e, A, y) - mse(c - h * e, A, y)) / (2 * h) for e in np.eye(3)]
    assert np.allclose(grad(c, A, y), num, rtol=1e-4)


def test_standardize():                          # 열마다 평균 0 · 표준편차 1
    Z, _, _ = standardize(make_xy(t, "tea")[0])
    assert np.allclose(Z.mean(axis=0), 0) and np.allclose(Z.std(axis=0), 1)


def test_scaled_gd_finds_lstsq_answer():         # 표준화 + 경사 하강 = lstsq와 같은 답 (메뉴 셋 모두)
    for m in np.unique(t["menu"]):
        X, y = make_xy(t, m)
        Z, mu, sd = standardize(X)
        coef = unscale(gd(add_ones(Z), y, 0.1, 300), mu, sd)
        assert np.allclose(coef, fit(X, y), atol=1e-6)
