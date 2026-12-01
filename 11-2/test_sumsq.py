import numpy as np
from sumsq import sum_sq_list, sum_sq_array


def test_small():
    assert sum_sq_list([1, 2, 3]) == 14
    assert sum_sq_array(np.array([1, 2, 3])) == 14


def test_million():
    n = 1_000_000
    assert sum_sq_array(np.arange(n)) == sum_sq_list(range(n))
