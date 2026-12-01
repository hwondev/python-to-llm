import numpy as np


def test_rebuild():
    A = np.random.default_rng(1).normal(size=(5, 3))
    U, s, Vt = np.linalg.svd(A, full_matrices=False)
    assert np.allclose(U @ np.diag(s) @ Vt, A)


def test_orthonormal():
    A = np.random.default_rng(2).normal(size=(4, 6))
    U, s, Vt = np.linalg.svd(A)
    assert np.allclose(U.T @ U, np.eye(4))
    assert np.allclose(Vt @ Vt.T, np.eye(6))
    assert np.all(s >= 0) and np.all(np.diff(s) <= 0)


def test_pieces_error():
    A = np.random.default_rng(3).normal(size=(6, 5))
    U, s, Vt = np.linalg.svd(A, full_matrices=False)
    A2 = U[:, :2] @ np.diag(s[:2]) @ Vt[:2]
    assert np.isclose(np.linalg.norm(A - A2, 2), s[2])
