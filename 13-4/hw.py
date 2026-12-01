import numpy as np
from proj import project


def proj_matrix(A):                              # 13-3 과제 답
    A = np.asarray(A, float)
    return A @ np.linalg.solve(A.T @ A, A.T)     # project의 b 자리에 단위 행렬


if __name__ == "__main__":
    A = np.array([[1, 2], [4, 5], [7, 8]])       # 13-3의 평면
    P = proj_matrix(A)
    b = np.array([6, 15, 25])
    print(P.round(4))
    print("P @ b == 그림자", np.allclose(P @ b, project(A, b)[0]))
    print("P @ P == P", np.allclose(P @ P, P), "   P.T == P", np.allclose(P.T, P))
