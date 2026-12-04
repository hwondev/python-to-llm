import numpy as np

from linreg import add_ones


def sigmoid(z):                                  # 아무 수나 → 0과 1 사이
    return 1 / (1 + np.exp(-z))


def proba(coef, X):                              # 바쁠 확률
    return sigmoid(add_ones(X) @ coef)


def log_loss(p, y):                              # 정답 쪽 확률이 작을수록 벌점이 커져요
    return -np.mean(y * np.log(p) + (1 - y) * np.log(1 - p))


def grad(coef, A, y):                            # 로그 손실의 기울기 = A.T @ (확률 − 정답) / n
    return A.T @ (sigmoid(A @ coef) - y) / len(y)


def fit_logit(X, y, lr=0.5, steps=1000):         # 22-2의 경사 하강 그대로
    A = add_ones(X)
    coef = np.zeros(A.shape[1])
    for _ in range(steps):
        coef = coef - lr * grad(coef, A, y)
    return coef
