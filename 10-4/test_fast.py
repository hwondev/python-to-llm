import pytest
from matrix import Matrix, identity
from square import square
from fast import matmul_fast


def test_same_as_matmul():
    for n in [1, 2, 5, 10]:
        M = square(n)
        assert matmul_fast(M, M) == M @ M
    A = Matrix([[1, 2, 3], [4, 5, 6]])           # 2 × 3 @ 3 × 2
    assert matmul_fast(A, A.transpose()) == A @ A.transpose()


def test_identity():
    M = square(4)
    assert matmul_fast(identity(4), M) == M


def test_wrong_shape():
    with pytest.raises(ValueError):
        matmul_fast(Matrix([[1, 2]]), Matrix([[1, 2]]))
