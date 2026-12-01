import numpy as np
from gs import gram_schmidt, qr, lstsq_qr


def test_columns_orthonormal():
    A = np.random.default_rng(0).random((6, 4))
    Q = gram_schmidt(A)
    assert np.allclose(Q.T @ Q, np.eye(4))       # 서로 직각 · 길이 1


def test_qr_rebuilds_a():
    A = np.random.default_rng(1).random((5, 3))
    Q, R = qr(A)
    assert np.allclose(Q @ R, A)
    assert np.allclose(R, np.triu(R))            # 대각선 아래는 0


def test_matches_lstsq():
    rng = np.random.default_rng(2)
    A, b = rng.random((20, 3)), rng.random(20)
    assert np.allclose(lstsq_qr(A, b), np.linalg.lstsq(A, b)[0])
