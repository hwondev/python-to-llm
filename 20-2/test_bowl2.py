import numpy as np

from bowl2 import H, descend, grad
from eig import tilted


def test_eigenvalues_are_curvatures():           # 반듯해도 기울어져도 굽은 정도는 2와 20
    assert np.allclose(np.linalg.eigvalsh(H), [2, 20])
    assert np.allclose(np.linalg.eigvalsh(tilted), [2, 20])


def test_past_largest_limit_runs_away():         # 한계 2 / 20 = 0.1을 넘으면 y가 튀어 나가요
    y = descend(grad, np.array([10.0, 1.0]), 0.11, 30)[-1][1]
    assert abs(y) > 1
