import numpy as np

from docs import DOCS
from kmeans import assign, best
from text import counts, idf, tfidf, vocab

V = vocab(DOCS)
N = counts(DOCS, V)
w = idf(N)
X = tfidf(N, w)
for k in (2, 4):                                 # ① 무리 수 바꾸기
    C, lab = best(X, k)
    groups = [np.flatnonzero(lab == j).tolist() for j in range(k)]
    print(f"① k {k} →", " · ".join(str(g) for g in sorted(groups)))
C, lab = best(X, 3)
x = tfidf(counts(["라떼 케이크 달콤 좋음"], V), w)   # ② 섞인 후기
j = assign(x, C)[0]
print("② 라떼 케이크 달콤 좋음 → 글", np.flatnonzero(lab == j).tolist(), "무리")
