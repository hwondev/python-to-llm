import numpy as np


def rref(A, tol=1e-10):                          # 소거를 끝까지 — 피벗은 1, 위아래는 0
    R = np.array(A, dtype=float)
    m, n = R.shape
    pivots = []
    for k in range(n):
        r = len(pivots)                          # 다음 피벗이 설 줄
        if r == m:
            break
        p = r + np.argmax(np.abs(R[r:, k]))
        if abs(R[p, k]) < tol:                   # 피벗 없음 → 자유 열
            continue
        R[[r, p]] = R[[p, r]]
        R[r] /= R[r, k]                          # 피벗을 1로
        for i in range(m):
            if i != r:
                R[i] -= R[i, k] * R[r]           # 위아래 칸을 0으로
        pivots.append(k)
    return R, pivots


def null_basis(A):                               # 영공간의 방향들을 줄로 모아서
    R, pivots = rref(A)
    n = R.shape[1]
    free = [k for k in range(n) if k not in pivots]
    basis = []
    for f in free:
        x = np.zeros(n)
        x[f] = 1                                 # 자유 열 하나만 1
        for i, k in enumerate(pivots):
            x[k] = 0 - R[i, f]                   # 피벗 칸은 그 줄의 식에서 바로
        basis.append(x)
    return np.array(basis).reshape(len(free), n)
