import numpy as np

A = np.array([[1, 2, 3], [4, 5, 6], [7, 8, 9]])  # 13-1의 행렬
n = np.array([1, -2, 1])                         # 영공간: A @ n = 0
print("줄마다 n과 내적", [int(row @ n) for row in A])
y = np.array([1, -2, 1])                         # 왼쪽 영공간: A.T @ y = 0
print("열마다 y와 내적", [int(col @ y) for col in A.T])
for b in ([6, 15, 24], [6, 15, 25]):
    print(f"b = {b}   y @ b = {y @ b}")
