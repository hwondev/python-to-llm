import numpy as np
from null import null_basis


def test_example():
    A = np.array([[1, 2, 3], [4, 5, 6], [7, 8, 9]])
    assert np.allclose(null_basis(A), [[1, -2, 1]])
    assert null_basis(np.eye(3)).shape == (0, 3)        # 영 벡터뿐


def test_four_dimensions():
    rng = np.random.default_rng(2)
    for r in range(1, 4):                        # 줄 4개 · 열 6개 · 랭크 r
        A = rng.random((4, r)) @ rng.random((r, 6))
        N, Y = null_basis(A), null_basis(A.T)
        assert N.shape == (6 - r, 6) and Y.shape == (4 - r, 4)
        assert np.allclose(A @ N.T, 0) and np.allclose(A.T @ Y.T, 0)
