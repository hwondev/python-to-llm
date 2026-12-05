import numpy as np

from customers import X
from kmeans import kmeans

C, lab = kmeans(X, 3, show=True)
for j in range(3):
    print(f"무리 {'abc'[j]} · {np.sum(lab == j)}명 · 중심 {C[j].round(1)}")
