import numpy as np

from docs import DOCS
from kmeans import best
from text import counts, idf, tfidf, vocab

V = vocab(DOCS)
N = counts(DOCS, V)


def test_counts_match_words():                   # 줄마다 합 = 그 글의 낱말 수
    assert N.sum(axis=1).tolist() == [len(d.split()) for d in DOCS]


def test_word_in_every_doc_weighs_zero():        # 모든 글에 나오는 낱말 → 무게 0
    w = idf(counts(["a b", "a c"], ["a", "b", "c"]))
    assert w.round(2).tolist() == [0.0, 0.69, 0.69]


def test_rows_have_length_one():                 # 글마다 길이 1
    assert np.allclose(np.linalg.norm(tfidf(N, idf(N)), axis=1), 1)


def test_three_topics():                         # 커피 · 디저트 · 공부 넷씩
    C, lab = best(tfidf(N, idf(N)), 3)
    groups = sorted(np.flatnonzero(lab == j).tolist() for j in range(3))
    assert groups == [[0, 1, 2, 3], [4, 5, 6, 7], [8, 9, 10, 11]]
