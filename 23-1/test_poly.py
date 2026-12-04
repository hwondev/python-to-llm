import numpy as np

from models import Line, Pipe
from overfit import errors
from poly import Powers
from report import load
from split import choose, split
from xy import make_xy

X, y = make_xy(load()[0], "americano")
day = np.arange(len(y))


def test_degree_one_is_the_line():               # 1차 곡선 = 22-1의 직선 그대로
    curve = Pipe(Powers(1), Line()).fit(X, y).predict(X)
    line = Line().fit(X, y).predict(X)
    assert np.allclose(curve, line)


def test_train_error_never_rises():              # 차수를 올리면 배운 오차는 줄기만 해요
    train = [errors(d, X, y, day < 10, day >= 10)[0] for d in range(1, 8)]
    assert all(b <= a + 1e-9 for a, b in zip(train, train[1:]))


def test_split_and_choose():                     # 36 · 12 · 12일 · 검증으로 4차
    tr, va, te = split(len(y), 36, 48)
    assert (tr.sum(), va.sum(), te.sum()) == (36, 12, 12)
    assert not (tr & va).any() and not (va & te).any()
    best, val = choose(X, y, tr, va)
    assert best == 4 and val[4] == min(val.values())
