import numpy as np
from colsum import matvec

A = np.array([[2, 1], [1, 3]])
x = np.array([3, 2])
print(A * x)                                     # 열마다 x의 숫자가 곱해져요
print(matvec(A, x), A @ x)
