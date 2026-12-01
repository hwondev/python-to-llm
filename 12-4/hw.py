import numpy as np
from lu import lu

A = np.array([[4, 2, 2], [2, 3, 3], [2, 3, 5]])  # 12-3에서 손으로 푼 행렬
L, U = lu(A)
print(L)
print(U)
print(np.allclose(L @ U, A))
