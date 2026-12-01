import numpy as np
from matrix import Matrix


def test_add_like_list():
    nums = [3, 1, 4, 1, 5]
    a = np.array(nums)
    assert (a + 1).tolist() == [x + 1 for x in nums]   # 칸마다 1 더하기


def test_one_dtype():
    a = np.array([1, 2.5])
    assert a.dtype == np.float64                 # 하나라도 실수면 모두 실수


def test_matmul_like_matrix():
    rows = [[1, 2], [3, 4]]
    M = Matrix(rows)                             # 09-4에서 만든 행렬
    A = np.array(rows)
    assert (A @ A).tolist() == (M @ M).rows
