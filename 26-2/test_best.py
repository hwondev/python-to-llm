import numpy as np

from customers import X
from kmeans import best, cost, kmeans
from shop2 import X2


def test_cost_falls_as_k_grows():                # k가 늘면 비용이 줄어요
    c1, c2, c3 = (cost(X, *kmeans(X, k)) for k in (1, 2, 3))
    assert c1 > c2 > c3


def test_bad_start_gets_stuck():                 # seed 3은 갇혀요
    assert cost(X2, *kmeans(X2, 4, seed=3)) > 400


def test_best_finds_four_groups():               # 열 번 중 가장 좋은 답 → 8명씩
    C, lab = best(X2, 4)
    assert np.bincount(lab).tolist() == [8, 8, 8, 8]
