import numpy as np

from compare import rmse
from linreg import fit, predict
from report import load
from xy import make_xy

t, _ = load()


def test_recovers_hidden_rule():                 # 숨긴 규칙 1.5잔 · 주말 8잔 가까이
    w_temp, w_end, b = fit(*make_xy(t, "americano"))
    assert abs(w_temp - 1.5) < 0.2 and abs(w_end - 8) < 1


def test_predict_is_weighted_sum():              # 예측 = 기온 × w + 주말 × w + 절편
    coef = np.array([1.5, 8.0, 7.0])
    assert predict(coef, np.array([[20.0, 1.0]]))[0] == 20 * 1.5 + 8 + 7


def test_weekend_helps_tea():                    # 차는 주말을 넣으면 시험 오차가 줄어요
    X, y = make_xy(t, "tea")
    tr = np.arange(len(y)) < 40
    e1 = rmse(predict(fit(X[tr, :1], y[tr]), X[~tr, :1]), y[~tr])
    e2 = rmse(predict(fit(X[tr], y[tr]), X[~tr]), y[~tr])
    assert e2 < e1
