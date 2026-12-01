import numpy as np
from brute import brute

A = np.array([[1, 2], [3, 1]])
print(brute(A, np.array([5, 5])))                # 답 (1, 2)
print(1 * A[:, 0] + 2 * A[:, 1])                 # 열 그림 — 열을 1번, 2번 섞기
print(brute(A, np.array([4, 5])))                # b만 바꾸면?
