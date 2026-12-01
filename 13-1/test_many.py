import numpy as np
from lu import lu
from many import lu_solve_many


def test_matches_solve():                        # 12-4 과제 답
    rng = np.random.default_rng(13)
    A = rng.random((4, 4)) + 4 * np.eye(4)       # 대각선이 커서 줄을 안 바꿔도 돼요
    B = rng.random((4, 3))
    L, U = lu(A)
    assert np.allclose(lu_solve_many(L, U, B), np.linalg.solve(A, B))


def test_shape():
    L, U = lu(np.array([[4, 2, 2], [2, 3, 3], [2, 3, 5]]))
    assert lu_solve_many(L, U, np.ones((3, 5))).shape == (3, 5)
