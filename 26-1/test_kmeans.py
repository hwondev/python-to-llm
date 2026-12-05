import numpy as np

from customers import X
from kmeans import assign, cost, kmeans, update


def test_assign_nearest():                       # 가장 가까운 중심의 번호
    P = np.array([[0, 0], [10, 0]])
    C = np.array([[1, 1], [9, 2], [5, 5]])
    assert assign(P, C).tolist() == [0, 1]


def test_update_mean():                          # 새 중심 = 무리의 평균
    P = np.array([[0.0, 0], [2, 0], [10, 10]])
    assert update(P, np.array([0, 0, 1]), 2).tolist() == [[1, 0], [10, 10]]


def test_three_groups():                         # 손님 30명 → 10명씩 · 비용 58.1
    C, lab = kmeans(X, 3)
    assert np.bincount(lab).tolist() == [10, 10, 10]
    assert round(cost(X, C, lab), 1) == 58.1
