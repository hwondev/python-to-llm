import numpy as np
from elim import solve_by_hand


def test_matches_solve():
    rng = np.random.default_rng(3)
    A = rng.random((5, 5))
    b = rng.random(5)
    assert np.allclose(solve_by_hand(A, b), np.linalg.solve(A, b))


def test_zero_pivot_needs_swap():
    assert np.allclose(solve_by_hand([[0, 1], [1, 1]], [1, 2]), [1, 1])


def test_tiny_pivot():
    assert np.allclose(solve_by_hand([[1e-17, 1], [1, 1]], [1, 2]), [1, 1])
