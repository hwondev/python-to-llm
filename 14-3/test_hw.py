import numpy as np
from hw import second


def test_second():
    for seed in range(5):
        Q, _ = np.linalg.qr(np.random.default_rng(seed).normal(size=(3, 3)))
        A = Q @ np.diag([5, 3, 1]) @ Q.T
        assert np.isclose(second(A), 3)
