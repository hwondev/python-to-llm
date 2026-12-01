import numpy as np

A = np.array([[1, 2], [0, 3]])                   # 대칭이 아닌 행렬
lam, X = np.linalg.eig(A)                        # 고유벡터들을 열로 세운 X
lam, X = lam.real, X.real                        # 허수 부분은 모두 0
L = np.diag(lam)                                 # 고유값만 대각선에
print("고유값", lam)
print("X =", X.round(4).tolist())
print("X @ L @ inv(X) == A", np.allclose(X @ L @ np.linalg.inv(X), A))
print("A @ X == X @ L", np.allclose(A @ X, X @ L))
