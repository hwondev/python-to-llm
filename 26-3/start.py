import sys

import numpy as np

from kmeans import cost, kmeans
from look import show
from shop2 import X2

seed = int(sys.argv[1])
first = np.random.default_rng(seed).choice(len(X2), 4, replace=False)
print("첫 중심 네 개:", X2[first].tolist())      # kmeans가 처음 뽑는 점과 같아요
C, lab = kmeans(X2, 4, seed=seed)
show(X2, lab, C)
print(f"seed {seed} · 비용 {cost(X2, C, lab):.1f}")
