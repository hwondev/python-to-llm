import numpy as np
from hw import orth_basis


def test_count_is_rank():
    rng = np.random.default_rng(0)
    for A in (np.arange(1, 10).reshape(3, 3), rng.random((5, 3)),
              rng.random((4, 2)) @ rng.random((2, 6))):   # 랭크 3 · 3 · 2
        assert orth_basis(A).shape[1] == np.linalg.matrix_rank(A)


def test_orthonormal():
    Q = orth_basis(np.arange(1, 10).reshape(3, 3))
    assert np.allclose(Q.T @ Q, np.eye(2))
