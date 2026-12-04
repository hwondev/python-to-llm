import numpy as np

from compare import rmse
from models import Line, Pipe
from overfit import errors
from poly import Powers
from report import load
from split import choose, split
from xy import make_xy

t = load()[0]


def test_more_days_less_overfit():               # 20일로 배우면 시험 오차가 확 줄어요
    X, y = make_xy(t, "americano")
    day = np.arange(len(y))
    a, b = errors(7, X, y, day < 20, day >= 20)
    assert round(a, 1) == 1.6 and round(b, 1) == 5.8


def test_latte_validation_picks_three():         # 검증은 3차 · 테스트는 1차가 더 작아요
    X, y = make_xy(t, "latte")
    tr, va, te = split(len(y), 36, 48)
    best, val = choose(X, y, tr, va)
    assert best == 3 and val[3] < val[1] < val[3] + 0.02
    one = Pipe(Powers(1), Line()).fit(X[tr], y[tr])
    three = Pipe(Powers(3), Line()).fit(X[tr], y[tr])
    assert rmse(one.predict(X[te]), y[te]) < rmse(three.predict(X[te]), y[te])
