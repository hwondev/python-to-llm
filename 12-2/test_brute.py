import numpy as np
from brute import brute

A = np.array([[1, 2], [3, 1]])
b = np.array([5, 5])


def test_found():
    assert brute(A, b) == [(1, 2)]


def test_column_picture():
    x0, x1 = brute(A, b)[0]
    assert np.array_equal(x0 * A[:, 0] + x1 * A[:, 1], b)
