import numpy as np


def pca(X, k=2):                                 # 주성분 분석 — 가운데로 모으고 SVD
    X = np.asarray(X, float)
    Xc = X - X.mean(axis=0)                      # 칸마다 평균 빼기
    U, s, Vt = np.linalg.svd(Xc, full_matrices=False)
    share = s**2 / (s**2).sum()                  # 방향마다 담은 퍼짐의 비율
    return Xc @ Vt[:k].T, Vt[:k], share          # 좌표 · 방향 · 비율
