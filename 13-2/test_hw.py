import numpy as np
from numpy.linalg import matrix_rank
from hw import independent_columns


def test_examples():
    assert independent_columns([[1, 2, 3], [4, 5, 6], [7, 8, 9]]) == [0, 1]
    assert independent_columns(np.eye(3)) == [0, 1, 2]
    assert independent_columns([[0, 1], [0, 2]]) == [1]      # 앞 열이 모두 0


def test_count_is_rank():
    rng = np.random.default_rng(13)
    for r in range(1, 5):                        # 랭크가 r이 되게 만든 6 x 5 행렬
        A = rng.random((6, r)) @ rng.random((r, 5))
        assert len(independent_columns(A)) == matrix_rank(A) == r
