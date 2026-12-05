import numpy as np


def linear(A, B):                                # 그냥 내적 — 25-2의 직선 길
    return A @ B.T


def rbf(A, B, g=0.5):                            # 가우스 커널 exp(−g‖x − z‖²) · 가까우면 1
    d2 = ((A[:, None] - B[None]) ** 2).sum(axis=2)
    return np.exp(-g * d2)
