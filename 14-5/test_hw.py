import numpy as np
from hw import rank_for


def test_diag():
    A = np.diag([3, 2, 1])
    assert [rank_for(A, r) for r in (0.5, 0.9, 0.95)] == [1, 2, 3]


def test_squares():
    A = np.random.default_rng(0).normal(size=(6, 4))
    s = np.linalg.svd(A, compute_uv=False)
    assert np.isclose((s**2).sum(), (A**2).sum())
