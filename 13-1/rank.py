import numpy as np


def rank_by_hand(A, tol=1e-10):                  # 소거하면서 피벗 세기
    U = np.array(A, dtype=float)
    m, n = U.shape
    r = 0                                        # 찾은 피벗 수 = 다음 피벗이 설 줄
    for k in range(n):                           # 왼쪽 열부터
        if r == m:
            break
        p = r + np.argmax(np.abs(U[r:, k]))      # 이 열에서 가장 큰 칸
        if abs(U[p, k]) < tol:                   # 0뿐이면 피벗 없음 → 다음 열
            continue
        U[[r, p]] = U[[p, r]]                    # 줄 바꾸기 (12-3)
        for i in range(r + 1, m):
            U[i, k:] -= U[i, k] / U[r, k] * U[r, k:]
        r += 1
    return r
