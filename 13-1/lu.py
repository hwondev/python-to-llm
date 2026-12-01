import numpy as np


def lu(A):                                       # 12-3 과제 답 — 배수를 L에 적기 (줄 바꾸기 없이)
    U = np.array(A, dtype=float)
    n = len(U)
    L = np.eye(n)                                # 대각선은 1
    for k in range(n):
        for i in range(k + 1, n):
            L[i, k] = U[i, k] / U[k, k]          # 배수를 버리지 않고 적어 두기
            U[i, k:] -= L[i, k] * U[k, k:]
    return L, U


def forward_sub(L, b):                           # 앞으로 대입 — 맨 위 줄부터
    n = len(b)
    y = np.zeros(n)
    for i in range(n):
        y[i] = (b[i] - L[i, :i] @ y[:i]) / L[i, i]
    return y


def back_sub(U, c):                              # 뒤로 대입 — 맨 아래 줄부터 (12-3)
    n = len(c)
    x = np.zeros(n)
    for i in range(n - 1, -1, -1):
        x[i] = (c[i] - U[i, i + 1:] @ x[i + 1:]) / U[i, i]
    return x


def lu_solve(L, U, b):                           # L y = b, 그다음 U x = y
    return back_sub(U, forward_sub(L, b))
