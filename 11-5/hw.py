import numpy as np
from rows import normalize_rows

X = np.array([[1, 1, 2],
              [3, 0, 1]])
P = normalize_rows(X)
print(P)
print(P.sum(axis=1))                             # 줄마다 합이 1.0
