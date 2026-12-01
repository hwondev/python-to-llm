import numpy as np


def test_diagonalize():
    A = np.random.default_rng(2).random((4, 4))
    lam, X = np.linalg.eig(A)
    assert np.allclose(X @ np.diag(lam) @ np.linalg.inv(X), A)


def test_symmetric_orthogonal():
    M = np.random.default_rng(3).normal(size=(5, 5))
    lam, Q = np.linalg.eigh(M + M.T)
    assert np.allclose(Q.T @ Q, np.eye(5))
    assert np.allclose(Q @ np.diag(lam) @ Q.T, M + M.T)


def test_power_by_eigenvalues():
    A = np.array([[1, 2], [0, 3]])
    lam, X = np.linalg.eig(A)
    A10 = X @ np.diag(lam**10) @ np.linalg.inv(X)
    assert np.allclose(A10, np.linalg.matrix_power(A, 10))
