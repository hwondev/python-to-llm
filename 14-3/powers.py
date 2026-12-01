import numpy as np

A = np.array([[1, 2], [0, 3]])
lam, X = np.linalg.eig(A)
lam, X = lam.real, X.real
Xinv = np.linalg.inv(X)
for k in (2, 10, 20):
    fast = X @ np.diag(lam**k) @ Xinv            # 고유값만 k제곱
    slow = np.linalg.matrix_power(A, k)          # 행렬을 k번 곱하기
    print(f"k = {k:>2}   {fast.round().astype(int).tolist()}   같음 {np.allclose(fast, slow)}")
