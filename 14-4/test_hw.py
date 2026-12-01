import numpy as np
from hw import sing_values


def test_three_points():
    A = np.array([[1, 1], [1, 2], [1, 3]])
    assert np.allclose(sing_values(A), np.linalg.svd(A, compute_uv=False))


def test_random():
    A = np.random.default_rng(0).normal(size=(6, 4))
    assert np.allclose(sing_values(A), np.linalg.svd(A, compute_uv=False))
