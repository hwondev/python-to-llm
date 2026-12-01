import numpy as np
from lu import lu
from many import lu_solve_many

A = np.array([[4, 2, 2], [2, 3, 3], [2, 3, 5]])  # 12-3에서 손으로 푼 행렬
B = np.array([[14, 8], [17, 8], [23, 10]])      # b 두 개를 열로
L, U = lu(A)                                     # 쪼개기는 한 번만
X = lu_solve_many(L, U, B)
print(X)
print(np.allclose(X, np.linalg.solve(A, B)))
