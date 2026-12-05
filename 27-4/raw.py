import numpy as np

from docs import DOCS
from kmeans import best
from text import counts, vocab

N = counts(DOCS, vocab(DOCS))
C, lab = best(N, 3)                              # 낱말 수 그대로 k-means
for j in range(3):
    ids = np.flatnonzero(lab == j).tolist()
    print(f"무리 {'abc'[j]}: 글 {ids} · 낱말 수 {N[ids].sum(axis=1).astype(int).tolist()}")
