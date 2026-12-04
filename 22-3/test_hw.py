import numpy as np

from gdreg import gd, mse
from linreg import add_ones, fit
from report import load
from scale import standardize, unscale
from xy import make_xy

X, y = make_xy(load()[0], "americano")
Z, mu, sd = standardize(X)
B = add_ones(Z)


def test_rate_above_limit_blows_up():            # 0.5는 내려가고 0.8은 튀어요
    assert mse(gd(B, y, 0.5, 10), B, y) < 8 < mse(gd(B, y, 0.8, 10), B, y)


def test_fahrenheit_keeps_scaled_coef():         # 화씨로 바꿔도 표준화 계수는 그대로
    F = X.copy()
    F[:, 0] = X[:, 0] * 1.8 + 32
    Zf, muf, sdf = standardize(F)
    assert np.allclose(gd(add_ones(Zf), y, 0.1, 300), gd(B, y, 0.1, 300))
    assert np.allclose(unscale(gd(add_ones(Zf), y, 0.1, 300), muf, sdf), fit(F, y))
