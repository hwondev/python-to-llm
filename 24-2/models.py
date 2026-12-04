import numpy as np

from linreg import add_ones
from logit import fit_logit, sigmoid


class Line:                                      # 직선 회귀 — 몇 잔?
    def fit(self, X, y):
        self.coef, *_ = np.linalg.lstsq(add_ones(X), y)
        return self

    def predict(self, X):
        return add_ones(X) @ self.coef


class Logistic:                                  # 로지스틱 회귀 — 바쁠까?
    def __init__(self, lr=0.5, steps=1000):
        self.lr, self.steps = lr, steps

    def fit(self, X, y):
        self.coef = fit_logit(X, y, self.lr, self.steps)
        return self

    def proba(self, X):
        return sigmoid(add_ones(X) @ self.coef)

    def predict(self, X):                        # 확률 0.5 이상이면 1
        return (self.proba(X) >= 0.5).astype(float)


class Majority:                                  # 비교용 — 배운 기록에서 더 많은 쪽만 찍어요
    def fit(self, X, y):
        self.label = float(y.mean() >= 0.5)
        return self

    def predict(self, X):
        return np.full(len(X), self.label)

    def proba(self, X):                          # 늘 같은 쪽 — 확률도 0 아니면 1
        return np.full(len(X), self.label)


class Scaler:                                    # 배울 때의 평균 · 표준편차를 기억해요
    def fit(self, X):
        self.mu, self.sd = X.mean(axis=0), X.std(axis=0)
        return self

    def transform(self, X):
        return (X - self.mu) / self.sd


class Pipe:                                      # 표준화 → 모델 이어 붙이기
    def __init__(self, scaler, model):
        self.scaler, self.model = scaler, model

    def fit(self, X, y):
        Z = self.scaler.fit(X).transform(X)
        self.model.fit(Z, y)
        return self

    def predict(self, X):
        return self.model.predict(self.scaler.transform(X))

    def proba(self, X):                          # 표준화한 뒤 모델의 확률
        return self.model.proba(self.scaler.transform(X))
