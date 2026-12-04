import numpy as np


def dist(A, B):                                  # A의 날마다 B의 날까지 거리 — 표 하나로
    return np.sqrt(((A[:, None, :] - B[None, :, :]) ** 2).sum(axis=2))


class KNN:                                       # 가장 비슷한 k날의 다수결
    def __init__(self, k=5):
        self.k = k

    def fit(self, X, y):                         # 배우기 = 그냥 기억해 두기
        self.X, self.y = X, y
        return self

    def proba(self, X):                          # 가까운 k날 중 바쁜 날의 비율
        near = np.argsort(dist(X, self.X), axis=1, kind="stable")[:, :self.k]
        return self.y[near].mean(axis=1)

    def predict(self, X):                        # 절반 이상이 바빴으면 1
        return (self.proba(X) >= 0.5).astype(float)
