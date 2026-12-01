import numpy as np


def power(A, steps=100):                         # 14-2에서 가져옴 — 곱하기만으로 가장 큰 고유값
    A = np.asarray(A, float)
    v = np.ones(len(A))                          # 모두 1인 벡터에서 시작
    for _ in range(steps):
        v = A @ v
        v /= np.linalg.norm(v)                   # 길이를 1로 — 숫자가 끝없이 커지지 않게
    return v @ A @ v, v                          # λ 어림 · 방향

