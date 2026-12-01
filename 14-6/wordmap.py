import numpy as np
from pca import pca
from words import FEATS, WORDS, X

Z, D, share = pca(X, k=2)
print("평균", X.mean(axis=0))
print("담은 비율", share.round(3), "  두 방향 합", round(float(share[:2].sum()), 3))
for i, d in enumerate(D, 1):
    print(f"방향 {i}", "  ".join(f"{f} {v:+.2f}" for f, v in zip(FEATS, d)))
for w, (a, b) in zip(WORDS, Z):
    print(f"{a:6.2f} {b:6.2f}   {w}")
