import numpy as np

from bowl2 import descend, grad
from eig import tilted


def test_best_rate_both_shrink():                # 2/22면 x, y 비율 크기가 0.8182로 같아요
    x, y = descend(grad, np.array([10.0, 1.0]), 2 / 22, 30)[-1]
    assert np.isclose(x, 10 * (9 / 11) ** 30) and np.isclose(y, (9 / 11) ** 30)


def test_tilted_runs_along_steep_direction():    # 0.11이면 고유값 20의 방향 (1, 1)로 튀어요
    x, y = descend(lambda p: tilted @ p, np.array([10.0, 1.0]), 0.11, 30)[-1]
    assert x > 1000 and np.isclose(x, y, rtol=1e-3)
