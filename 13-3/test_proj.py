import numpy as np
from proj import project_line, project


def test_line():
    p = project_line([2, 1], [1, 3])
    assert np.allclose(p, [2, 1])
    assert np.isclose((np.array([1, 3]) - p) @ [2, 1], 0)     # 차이 ⊥ a


def test_error_is_perpendicular():
    rng = np.random.default_rng(5)
    A = rng.random((6, 3))                       # 줄 6개 · 열 3개
    b = rng.random(6)
    p, x_hat = project(A, b)
    assert np.allclose(A.T @ (b - p), 0)         # 차이 ⊥ 모든 열
    assert np.allclose(x_hat, np.linalg.lstsq(A, b)[0])


def test_already_inside():
    A = np.array([[1, 2], [4, 5], [7, 8]])
    p, _ = project(A, [6, 15, 24])               # 평면 위의 b는 그대로
    assert np.allclose(p, [6, 15, 24])
