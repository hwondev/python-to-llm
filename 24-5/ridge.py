import numpy as np

from linreg import add_ones


def fit_ridge(A, y, lam):                        # (AᵀA + λP) w = Aᵀy
    P = np.eye(A.shape[1])
    P[-1, -1] = 0                                # 절편(마지막 열)에는 벌점 없음
    return np.linalg.solve(A.T @ A + lam * P, A.T @ y)


class Ridge:                                     # 계수가 클수록 벌점 · Line처럼 써요
    def __init__(self, lam):
        self.lam = lam

    def fit(self, X, y):
        self.coef = fit_ridge(add_ones(X), y, self.lam)
        return self

    def predict(self, X):
        return add_ones(X) @ self.coef
