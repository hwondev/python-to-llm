import numpy as np


def brute(A, b, lo=-5, hi=5):                    # 12-1 과제 답 — 마구 넣어 보기
    found = []
    for x0 in range(lo, hi + 1):
        for x1 in range(lo, hi + 1):
            x = np.array([x0, x1])
            if np.array_equal(A @ x, b):         # 맞으면 적어 두기
                found.append((x0, x1))
    return found
