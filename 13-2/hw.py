import numpy as np
from numpy.linalg import matrix_rank


def independent_columns(A):                      # 13-1 과제 답
    A = np.asarray(A)
    picked, r = [], 0
    for j in range(A.shape[1]):
        new = matrix_rank(A[:, :j + 1])          # 왼쪽부터 j번 열까지 담고 랭크 재기
        if new > r:                              # 랭크가 늘었으면 새 방향
            picked.append(j)
            r = new
    return picked


if __name__ == "__main__":
    A = np.array([[1, 2, 3], [4, 5, 6], [7, 8, 9]])
    print(independent_columns(A))
    B = np.array([[1, 2, 3, 0], [2, 4, 6, 1], [3, 6, 9, 1]])
    print(independent_columns(B))
