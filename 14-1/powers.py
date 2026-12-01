import numpy as np

A = np.array([[2, 1], [1, 2]])
v = np.array([1.0, 0.0])
for k in range(1, 9):
    v = A @ v                                    # 한 번 더 곱하기
    print(f"{k}번 곱한 뒤   v = {v}   방향 {(v / np.linalg.norm(v)).round(4)}")
