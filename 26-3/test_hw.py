from kmeans import best, cost, kmeans
from shop2 import X2


def test_elbow_at_k4():                          # X2 · best → k 4에서 51.0
    assert round(cost(X2, *best(X2, 4)), 1) == 51.0


def test_stuck_33_of_100():                      # 비용 100보다 크면 갇힘 → 33번
    assert sum(cost(X2, *kmeans(X2, 4, seed=s)) > 100 for s in range(100)) == 33
