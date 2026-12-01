import numpy as np
from numpy.linalg import matrix_rank

A = np.array([[1, 2, 3], [4, 5, 6], [7, 8, 9]])  # 12-2에서 solve가 엉뚱한 답을 낸 행렬
print("A의 랭크", matrix_rank(A))
for b in ([6, 15, 24], [6, 15, 25]):
    Ab = np.column_stack([A, b])                 # b를 열로 하나 더 붙이기
    r = matrix_rank(Ab)
    print(f"b = {b}   [A b]의 랭크 {r}   →", "닿아요" if r == matrix_rank(A) else "안 닿아요")
