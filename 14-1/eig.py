import numpy as np

A = np.array([[2, 1], [1, 2]])                   # 대칭 행렬 — A.T == A
lam, X = np.linalg.eigh(A)                       # 고유값들(작은 것부터) · 고유벡터들(열)
print("고유값", lam)
print("고유벡터(열)", X.round(4).tolist())
for i in range(2):
    x = X[:, i]
    print(f"A @ x = {(A @ x).round(4)}   {lam[i]:g} * x = {(lam[i] * x).round(4)}")
print(f"고유값의 합 {lam.sum():g} = 대각선의 합 {np.trace(A)}")
print(f"고유값의 곱 {lam.prod():g} = det {np.linalg.det(A):.4f}")
