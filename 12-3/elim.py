import numpy as np


def eliminate(A, b):                             # 앞으로 소거 — 위 삼각 U와 c
    U = np.array(A, dtype=float)                 # 복사본에서 일해요
    c = np.array(b, dtype=float)
    n = len(c)
    for k in range(n):                           # k번 줄이 피벗 줄
        p = k + np.argmax(abs(U[k:, k]))         # 아래에서 가장 큰 피벗 고르기
        if U[p, k] == 0:
            raise ValueError("피벗이 0 — 답이 하나가 아니에요")
        U[[k, p]] = U[[p, k]]                    # 줄 바꾸기
        c[[k, p]] = c[[p, k]]
        for i in range(k + 1, n):
            m = U[i, k] / U[k, k]                # 피벗 줄의 몇 배를 뺄지
            U[i, k:] -= m * U[k, k:]
            c[i] -= m * c[k]
    return U, c


def back_sub(U, c):                              # 뒤로 대입 — 아래 줄부터
    n = len(c)
    x = np.zeros(n)
    for i in range(n - 1, -1, -1):
        x[i] = (c[i] - U[i, i + 1:] @ x[i + 1:]) / U[i, i]
    return x


def solve_by_hand(A, b):
    return back_sub(*eliminate(A, b))
