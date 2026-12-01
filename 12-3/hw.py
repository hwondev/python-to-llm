import numpy as np
from classify import classify

P = np.array([[1, 2], [2, 4]])                   # 오른쪽 열 = 왼쪽 열의 두 배
print(classify(np.array([[1, 2], [3, 1]]), [4, 5]))
print(classify(P, [5, 6]))
print(classify(P, [5, 10]))
