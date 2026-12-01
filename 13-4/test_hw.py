import numpy as np
from hw import proj_matrix
from proj import project


def test_example():
    A = np.array([[1, 2], [4, 5], [7, 8]])
    P = proj_matrix(A)
    assert np.allclose(P @ [6, 15, 25], project(A, [6, 15, 25])[0])
    assert np.allclose(np.eye(3) - P, np.outer([1, -2, 1], [1, -2, 1]) / 6)   # I − P = y yᵀ / 6


def test_properties():
    rng = np.random.default_rng(13)
    A = rng.random((5, 2))
    P = proj_matrix(A)
    assert np.allclose(P @ P, P) and np.allclose(P.T, P)
