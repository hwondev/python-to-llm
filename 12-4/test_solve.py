import numpy as np
from lu import lu, lu_solve


def test_lu_solve_many_b():
    rng = np.random.default_rng(4)
    A = rng.random((5, 5)) + 5 * np.eye(5)       # 대각선이 커서 줄을 안 바꿔도 돼요
    L, U = lu(A)                                 # 한 번만 쪼개고
    for _ in range(3):                           # b가 바뀔 때마다 대입만
        b = rng.random(5)
        assert np.allclose(lu_solve(L, U, b), np.linalg.solve(A, b))


def test_inverse():
    A = np.array([[4, 2, 2], [2, 3, 3], [2, 3, 5]])
    assert np.allclose(A @ np.linalg.inv(A), np.eye(3))
