import numpy as np

from tree import Tree


def test_depth0_is_mean():                       # 깊이 0 → 잎 하나 · 전체 비율
    X, y = np.array([[1.0], [2], [3], [4]]), np.array([0.0, 0, 0, 1])
    assert Tree(depth=0).fit(X, y).proba(X).tolist() == [0.25] * 4


def test_learns_two_steps():                     # 질문 둘이 필요한 규칙도 배워요
    X = np.array([[20.0, 0], [20, 1], [30, 0], [30, 1]])
    y = np.array([0.0, 0, 0, 1])                 # 따뜻하고 주말일 때만 바빠요
    assert Tree(depth=2).fit(X, y).predict(X).tolist() == y.tolist()


def test_min_leaf():                             # 잎이 너무 작아지면 나누지 않아요
    X, y = np.array([[1.0], [2], [3], [4]]), np.array([0.0, 0, 0, 1])
    assert Tree(depth=5, min_leaf=2).fit(X, y).root == {"p": 0.25, "n": 4}
