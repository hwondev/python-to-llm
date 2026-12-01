import numpy as np

M = np.random.default_rng(1).normal(size=(4, 4))
S = M + M.T                                      # 대칭 행렬
lam, Q = np.linalg.eigh(S)
print("고유값", lam.round(4))
print("Q.T @ Q == I", np.allclose(Q.T @ Q, np.eye(4)))
print("S == Q @ L @ Q.T", np.allclose(S, Q @ np.diag(lam) @ Q.T))
parts = sum(lam[i] * np.outer(Q[:, i], Q[:, i]) for i in range(4))
print("S == 고유값 × 바깥곱의 합", np.allclose(S, parts))
