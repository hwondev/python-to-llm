import numpy as np

from knn import KNN, dist


def test_dist():                                 # 3 · 4 · 5 직각삼각형
    assert np.allclose(dist(np.array([[0.0, 0]]), np.array([[3.0, 4], [0, 0]])), [[5, 0]])


def test_k1_remembers():                         # k = 1 → 배운 날은 자기 자신이 이웃
    X = np.array([[20.0], [25], [30]])
    y = np.array([0.0, 1, 1])
    assert np.array_equal(KNN(1).fit(X, y).predict(X), y)


def test_k_all_is_mean():                        # k = 날 수면 어디서나 전체 비율
    X = np.array([[20.0], [25], [30], [35]])
    y = np.array([0.0, 0, 0, 1])
    assert np.allclose(KNN(4).fit(X, y).proba(np.array([[10.0], [40]])), 0.25)
