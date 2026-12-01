import numpy as np
from pca import pca
from words import WORDS, X


def nearest(word, k=2):                          # 14-6 과제 답 — 지도 위의 가장 가까운 이웃
    Z, D, share = pca(X, k)
    i = WORDS.index(word)
    d = np.linalg.norm(Z - Z[i], axis=1)         # 모든 단어까지의 거리
    d[i] = np.inf                                # 자기 자신은 빼기
    return WORDS[int(np.argmin(d))]


if __name__ == "__main__":
    for w in WORDS:
        print(f"{w} → {nearest(w)}   k=5: {nearest(w, k=5)}")
