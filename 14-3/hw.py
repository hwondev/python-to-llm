import numpy as np
from power import power


def second(A):                                   # 14-2 과제 답 — 그다음으로 큰 고유값
    lam1, v = power(A)
    B = A - lam1 * np.outer(v, v)                # 가장 큰 고유값만 지우기 (대칭 행렬)
    return power(B)[0]


if __name__ == "__main__":
    Q, _ = np.linalg.qr(np.random.default_rng(0).normal(size=(3, 3)))
    A = Q @ np.diag([5, 3, 1]) @ Q.T             # 고유값이 5, 3, 1인 대칭 행렬
    print(f"가장 큰 값 {power(A)[0]:.6f}   그다음 {second(A):.6f}")
