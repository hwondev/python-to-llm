import numpy as np
from lu import lu


def test_lu_rebuilds_A():                        # 12-3 과제 답
    A = np.array([[4, 2, 2], [2, 3, 3], [2, 3, 5]])
    L, U = lu(A)
    assert np.allclose(L @ U, A)


def test_two_triangles():
    L, U = lu(np.array([[4, 2, 2], [2, 3, 3], [2, 3, 5]]))
    assert np.allclose(L, np.tril(L))            # 대각선 위는 모두 0
    assert np.allclose(U, np.triu(U))            # 대각선 아래는 모두 0
    assert np.allclose(np.diag(L), 1)
