import numpy as np


def power(A, steps=100):                         # 14-1 과제 답 — 곱하기만으로 가장 큰 고유값
    A = np.asarray(A, float)
    v = np.ones(len(A))                          # 모두 1인 벡터에서 시작
    for _ in range(steps):
        v = A @ v
        v /= np.linalg.norm(v)                   # 길이를 1로 — 숫자가 끝없이 커지지 않게
    return v @ A @ v, v                          # λ 어림 · 방향


if __name__ == "__main__":
    lam, v = power([[2, 1], [1, 2]])
    print(f"λ = {lam:.6f}   v = {v.round(4)}")
    M = np.random.default_rng(0).random((5, 5))
    A = M + M.T                                  # 칸이 모두 양수인 대칭 행렬
    print(f"power {power(A)[0]:.6f}   eigh {np.linalg.eigvalsh(A)[-1]:.6f}")
