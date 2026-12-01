import numpy as np


def gram_schmidt(A, passes=2):                   # 열들을 서로 직각인 길이 1 벡터로
    A = np.asarray(A, float)
    Q = np.zeros_like(A)
    for j in range(A.shape[1]):
        v = A[:, j].copy()                       # j번 열에서 시작
        for _ in range(passes):                  # 한 번 더 빼서 반올림 찌꺼기까지
            for i in range(j):
                v -= (Q[:, i] @ v) * Q[:, i]     # 앞 방향 i로 내린 그림자를 빼기
        Q[:, j] = v / np.linalg.norm(v)          # 길이를 1로
    return Q


def qr(A):                                       # A = Q @ R
    Q = gram_schmidt(A)
    R = Q.T @ np.asarray(A, float)               # 위 삼각 행렬
    return Q, R


def back_sub(U, c):                              # 뒤로 대입 — 12-3
    n = len(c)
    x = np.zeros(n)
    for i in range(n - 1, -1, -1):
        x[i] = (c[i] - U[i, i + 1:] @ x[i + 1:]) / U[i, i]
    return x


def lstsq_qr(A, b):                              # 최소제곱을 QR로 — R @ x = Q.T @ b
    Q, R = qr(A)
    return back_sub(R, Q.T @ np.asarray(b, float))
