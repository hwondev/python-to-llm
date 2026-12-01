import numpy as np
from classify import classify


def test_three_cases():                          # 12-2 cases.py의 세 연립방정식
    P = np.array([[1, 2], [2, 4]])
    assert classify(np.array([[1, 2], [3, 1]]), [4, 5]) == "하나"
    assert classify(P, [5, 6]) == "없음"
    assert classify(P, [5, 10]) == "끝없이"


def test_one_agrees_with_solve():
    A = np.array([[2, 1], [1, 3]])
    assert classify(A, [8, 9]) == "하나"
    assert np.allclose(np.linalg.solve(A, [8, 9]), [3, 2])
