import numpy as np
from proj import project

A = np.array([[1, 2], [4, 5], [7, 8]])            # 13-1 행렬에서 독립인 두 열
b = np.array([6, 15, 25])                        # 평면에 닿지 않는 b
p, x_hat = project(A, b)
e = b - p
print("x_hat =", x_hat.round(4))
print("p =", p.round(4))
print("e =", e.round(4))
print("e × 6 =", (6 * e).round(4))
print("A.T @ e ≈ 0:", np.allclose(A.T @ e, 0))
