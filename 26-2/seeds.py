import numpy as np

from kmeans import cost, kmeans
from shop2 import X2

for seed in range(10):                           # 시작점만 바꿔 열 번
    C, lab = kmeans(X2, 4, seed=seed)
    sizes = np.bincount(lab, minlength=4).tolist()
    print(f"seed {seed} · 비용 {cost(X2, C, lab):5.1f} · 무리 크기 {sizes}")
