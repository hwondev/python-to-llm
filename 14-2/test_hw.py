import numpy as np
from hw import power


def test_two_by_two():
    lam, v = power([[2, 1], [1, 2]])
    assert np.isclose(lam, 3)
    assert np.allclose(v, np.array([1, 1]) / np.sqrt(2))


def test_matches_eigh():
    for seed in range(10):
        M = np.random.default_rng(seed).random((6, 6))
        A = M + M.T
        assert np.isclose(power(A)[0], np.linalg.eigvalsh(A)[-1])
