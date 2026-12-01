import numpy as np
from numpy.linalg import matrix_rank
from null import null_basis


def reaches(A, b):                               # 13-2 과제 답
    Y = null_basis(np.asarray(A).T)              # 왼쪽 영공간 방향들
    return bool(np.allclose(Y @ b, 0))           # 방향마다 b와 내적이 0인가


if __name__ == "__main__":
    A = np.array([[1, 2, 3], [4, 5, 6], [7, 8, 9]])
    for b in ([6, 15, 24], [6, 15, 25]):
        by_rank = matrix_rank(np.column_stack([A, b])) == matrix_rank(A)
        print(f"b = {b}   내적으로 {reaches(A, b)}   랭크로 {by_rank}")
