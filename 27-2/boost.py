import numpy as np

from logit import sigmoid


def weak(X, y, w):                               # 무게 준 틀림이 가장 적은 그루터기
    best = (np.inf, 0, 0.0, 1)                   # (틀림, 특징, 자리, 예 쪽 답)
    for j in range(X.shape[1]):
        t = np.unique(X[:, j])
        for c in (t[:-1] + t[1:]) / 2:           # 24-2처럼 이웃한 값의 한가운데
            yes = X[:, j] >= c
            for s in (1, -1):                    # 예 쪽이 바쁨(1)일 수도 한가(-1)일 수도
                err = w[np.where(yes, s, -s) != y].sum()
                if err < best[0]:
                    best = (err, j, c, s)
    return best


class Boost:                                     # 틀린 날에 무게를 싣는 그루터기 모음
    def __init__(self, n=10):
        self.n = n

    def fit(self, X, y01):
        y = 2 * y01 - 1                          # 바쁨 1 · 한가 −1
        w = np.full(len(y), 1 / len(y))          # 처음에는 날마다 같은 무게
        self.parts = []
        for _ in range(self.n):
            err, j, c, s = weak(X, y, w)
            err = min(max(err, 1e-10), 1 - 1e-10)  # 0이나 1이면 로그가 끝없어요
            a = 0.5 * np.log((1 - err) / err)    # 덜 틀린 그루터기일수록 큰 목소리
            h = np.where(X[:, j] >= c, s, -s)
            w = w * np.exp(-a * y * h)           # 틀린 날은 무겁게 · 맞힌 날은 가볍게
            w = w / w.sum()
            self.parts.append((a, j, c, s))
        return self

    def score(self, X):                          # 목소리 × 답(1 또는 −1)의 합
        return sum(a * np.where(X[:, j] >= c, s, -s) for a, j, c, s in self.parts)

    def proba(self, X):                          # 점수를 0과 1 사이로 — 22단원 시그모이드
        return sigmoid(2 * self.score(X))

    def predict(self, X):
        return (self.proba(X) >= 0.5).astype(float)
