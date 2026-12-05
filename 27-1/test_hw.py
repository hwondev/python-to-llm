import numpy as np

from docs import DOCS
from kmeans import assign, best
from text import counts, idf, tfidf, vocab

V = vocab(DOCS)
N = counts(DOCS, V)
X = tfidf(N, idf(N))


def test_two_groups():                           # k 2 → 공부 넷 · 나머지 여덟
    _, lab = best(X, 2)
    assert sorted(np.bincount(lab).tolist()) == [4, 8]


def test_mixed_review():                         # 섞인 후기 → 디저트 무리(글 4~7)
    C, lab = best(X, 3)
    j = assign(tfidf(counts(["라떼 케이크 달콤 좋음"], V), idf(N)), C)[0]
    assert np.flatnonzero(lab == j).tolist() == [4, 5, 6, 7]
