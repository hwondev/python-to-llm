import numpy as np
from elim import back_sub


def naive_solve(A, b):                           # 줄을 바꾸지 않는 소거
    U = np.array(A, dtype=float)
    c = np.array(b, dtype=float)
    n = len(c)
    for k in range(n):
        for i in range(k + 1, n):
            m = U[i, k] / U[k, k]                # 피벗이 0이나 아주 작아도 그냥 나눠요
            U[i, k:] -= m * U[k, k:]
            c[i] -= m * c[k]
    return back_sub(U, c)
