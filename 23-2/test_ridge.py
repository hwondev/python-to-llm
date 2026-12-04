import numpy as np

from compare import rmse
from models import Line, Pipe
from poly import Powers
from report import load
from ridge import Ridge, fit_ridge
from xy import make_xy

X, y = make_xy(load()[0], "americano")
tr = np.arange(len(y)) < 15


def test_zero_penalty_is_the_line():             # 벌점 0이면 lstsq 직선과 같은 계수
    assert np.allclose(Ridge(0).fit(X, y).coef, Line().fit(X, y).coef)


def test_tiny_example_by_hand():                 # 손으로 푼 답 · 벌점이 아주 크면 기울기 0
    A = np.array([[1.0, 1], [2, 1], [3, 1]])
    t = np.array([2.0, 4, 6])
    assert np.allclose(fit_ridge(A, t, 1), [4 / 3, 4 / 3])
    w, b = fit_ridge(A, t, 1e9)
    assert abs(w) < 1e-6 and np.isclose(b, t.mean())


def test_bigger_penalty_smaller_coef():          # λ ↑ → 계수 크기 ↓ · 배운 오차 ↑
    sizes, train = [], []
    for lam in (0, 0.01, 0.1, 1, 10):
        m = Pipe(Powers(7), Ridge(lam)).fit(X[tr], y[tr])
        sizes.append(np.linalg.norm(m.model.coef[:-1]))
        train.append(rmse(m.predict(X[tr]), y[tr]))
    assert all(b < a for a, b in zip(sizes, sizes[1:]))
    assert all(b > a for a, b in zip(train, train[1:]))
