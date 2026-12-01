import numpy as np
from numpy.linalg import matrix_rank
from rank import rank_by_hand


def test_examples():
    assert rank_by_hand([[1, 2, 3], [4, 5, 6], [7, 8, 9]]) == 2
    assert rank_by_hand([[1, 2], [2, 4], [3, 6]]) == 1      # 세로로 긴 행렬
    assert rank_by_hand([[0, 0, 1], [0, 0, 2]]) == 1        # 앞 열이 모두 0
    assert rank_by_hand(np.eye(4)) == 4


def test_agrees_with_numpy():
    rng = np.random.default_rng(1)
    for r in range(1, 5):                        # 랭크가 r이 되게 만든 6 x 5 행렬
        A = rng.random((6, r)) @ rng.random((r, 5))
        assert rank_by_hand(A) == matrix_rank(A) == r


def test_null_vector():
    A = np.array([[1, 2, 3], [4, 5, 6], [7, 8, 9]])
    assert np.allclose(A @ [1, -2, 1], 0)        # 영공간의 벡터
