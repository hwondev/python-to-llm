import numpy as np
from numpy.linalg import matrix_rank
from null import null_basis

B = np.array([[1, 2, 3, 0], [2, 4, 6, 1], [3, 6, 9, 1]])  # 과제 답의 그 행렬
rows, cols = B.shape
r = matrix_rank(B)
print(f"줄 {rows}개   열 {cols}개   랭크 {r}")
print(f"열공간 {r}   영공간 {cols - r}   줄 공간 {r}   왼쪽 영공간 {rows - r}")
N = null_basis(B)                                # 영공간 방향들
Y = null_basis(B.T)                              # 왼쪽 영공간 방향들
print("영공간 방향", N.round(3).tolist())
print("왼쪽 영공간 방향", Y.round(3).tolist())
print("B @ N.T 모두 0", np.allclose(B @ N.T, 0))
print("B.T @ Y.T 모두 0", np.allclose(B.T @ Y.T, 0))
