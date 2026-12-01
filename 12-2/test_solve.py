import numpy as np
import pytest


def test_solve_checks_out():
    rng = np.random.default_rng(2)
    A = rng.random((4, 4))
    b = rng.random(4)
    x = np.linalg.solve(A, b)
    assert np.allclose(A @ x, b)                 # 실수라 ==가 아니라 allclose


def test_parallel_columns():
    A = np.array([[1, 2], [2, 4]])
    with pytest.raises(np.linalg.LinAlgError):
        np.linalg.solve(A, np.array([5, 6]))
