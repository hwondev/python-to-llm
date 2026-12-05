import numpy as np

from docs import DOCS
from kmeans import best
from text import counts, idf, tfidf, vocab

V = vocab(DOCS)
N = counts(DOCS, V)
X = tfidf(N, idf(N))
k = 3                                            # 무리 수
C, lab = best(X, k)
for j in range(k):
    top = [V[t] for t in np.argsort(C[j])[::-1][:3]]   # 중심에서 무게가 큰 낱말 3개
    print(f"무리 {'abcd'[j]}: 글 {np.flatnonzero(lab == j).tolist()} · {' · '.join(top)}")
