import numpy as np


def vocab(docs):                                 # 모든 글의 낱말을 한 번씩, 가나다순
    return sorted({w for d in docs for w in d.split()})


def counts(docs, V):                             # 글마다 낱말 세기 → (글 수, 낱말 수) 표
    col = {w: j for j, w in enumerate(V)}
    N = np.zeros((len(docs), len(V)))
    for i, d in enumerate(docs):
        for w in d.split():
            if w in col:                         # 처음 보는 낱말은 건너뛰어요
                N[i, col[w]] += 1
    return N


def idf(N):                                      # 흔한 낱말일수록 작게 · 모든 글에 나오면 0
    return np.log(len(N) / (N > 0).sum(axis=0))


def tfidf(N, w):
    X = N / N.sum(axis=1, keepdims=True) * w     # 글 안 비율 × 낱말 무게
    return X / np.linalg.norm(X, axis=1, keepdims=True)  # 글마다 길이 1로
