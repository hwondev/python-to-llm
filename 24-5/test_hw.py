import numpy as np

from cvpred import cv_proba
from forest import Forest, bootstrap
from report import load
from roc import auc, roc_points
from tree import Tree
from xy import make_xy


def data():
    X, cups = make_xy(load()[0], "americano")
    return X, (cups >= 50).astype(float)


def test_every_seed_beats_one_tree():           # ① 씨앗이 달라도 0.9를 넘어요
    X, y = data()
    for s in range(5):
        assert auc(roc_points(cv_proba(lambda: Forest(50, seed=s), X, y), y)) > 0.9


def test_24_weekend_busy():                      # ② 평균 0.56 → 바쁨
    X, y = data()
    rng = np.random.default_rng(0)
    ans = []
    for _ in range(5):
        i = bootstrap(rng, len(y))
        ans.append(Tree(depth=99).fit(X[i], y[i]).proba(np.array([[24.0, 1]]))[0])
    assert np.isclose(np.mean(ans), 0.56)
