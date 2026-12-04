import numpy as np

from report import load
from tree import Tree
from xy import make_xy


def data():
    X, cups = make_xy(load()[0], "americano")
    return X, (cups >= 50).astype(float)


def test_min_leaf_8_root_only():                 # ① 8이면 뿌리가 곧 잎
    X, y = data()
    assert "j" not in Tree(depth=99, min_leaf=8).fit(X, y).root


def test_walk_three_days():                      # ② 손으로 탄 나무와 같아요
    X, y = data()
    p = Tree(depth=3).fit(X, y).proba(np.array([[26.0, 1], [23, 1], [30, 0]]))
    assert np.allclose(p, [1, 1 / 3, 1])
