import numpy as np
from square import square
from fast import matmul_fast


def test_same_answer_as_list():
    M = square(30)
    A = np.array(M.rows)
    assert np.array_equal(np.array(matmul_fast(M, M).rows), A @ A)   # 10단원 답과 같아요


def test_float_close_to_int():
    A = np.array(square(30).rows)
    F = A.astype(np.float64)
    assert np.allclose(F @ F, A @ A)             # 실수로 바꿔 곱해도 같은 값
