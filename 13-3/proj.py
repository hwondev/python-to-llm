import numpy as np


def project_line(a, b):                          # b를 a 방향 직선에 사영
    a, b = np.asarray(a, float), np.asarray(b, float)
    return (a @ b) / (a @ a) * a                 # 그림자 = (a · b / a · a) 배의 a


def project(A, b):                               # b를 A의 열공간에 사영 (열들이 독립일 때)
    A = np.asarray(A, float)
    x_hat = np.linalg.solve(A.T @ A, A.T @ b)    # 정규방정식 A.T @ A @ x = A.T @ b
    return A @ x_hat, x_hat
