import numpy as np
from numpy.linalg import matrix_rank
from hw import reaches


def test_examples():
    A = np.array([[1, 2, 3], [4, 5, 6], [7, 8, 9]])
    assert reaches(A, [6, 15, 24]) and not reaches(A, [6, 15, 25])
    assert reaches(np.eye(3), [1, 2, 3])         # 랭크가 꽉 차면 언제나 닿아요


def test_agrees_with_rank():
    rng = np.random.default_rng(3)
    A = rng.random((5, 2)) @ rng.random((2, 4))  # 5 x 4 · 랭크 2
    for b in (A @ rng.random(4), rng.random(5)):  # 닿는 b, 닿지 않는 b
        by_rank = matrix_rank(np.column_stack([A, b])) == matrix_rank(A)
        assert reaches(A, b) == by_rank
