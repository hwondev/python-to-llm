import numpy as np


def test_eig_definition():
    A = np.random.default_rng(0).random((4, 4))
    lam, X = np.linalg.eig(A)
    assert np.allclose(A @ X, X * lam)           # 열마다 A @ x = λ x


def test_trace_and_det():
    A = np.random.default_rng(1).random((3, 3))
    lam = np.linalg.eigvals(A)
    assert np.isclose(lam.sum(), np.trace(A))
    assert np.isclose(lam.prod(), np.linalg.det(A))


def test_projection_eigenvalues():
    A = np.array([[1, 2], [4, 5], [7, 8]], float)
    P = A @ np.linalg.solve(A.T @ A, A.T)        # 13-3 과제의 사영 행렬
    assert np.allclose(np.sort(np.linalg.eigvalsh(P)), [0, 1, 1])
