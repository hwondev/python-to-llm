import numpy as np

from linreg import add_ones, fit
from report import load
from xy import make_xy


def mse(coef, A, y):                             # 평균 제곱 오차 — 손실 그릇의 높이
    return np.mean((A @ coef - y) ** 2)


def grad(coef, A, y):                            # 열마다 2 × 평균(오차 × 그 열) — 20-4와 같은 식
    err = A @ coef - y
    return 2 * A.T @ err / len(y)


def gd(A, y, lr, steps):                         # 0에서 출발해 기울기 반대쪽으로 lr만큼씩
    coef = np.zeros(A.shape[1])
    for _ in range(steps):
        coef = coef - lr * grad(coef, A, y)
    return coef


if __name__ == "__main__":
    t, _ = load()
    X, y = make_xy(t, "americano")
    A = add_ones(X)
    for steps in (10, 100, 1000, 10000):
        c = gd(A, y, 0.001, steps)
        print(f"{steps:>5}걸음  기온 {c[0]:+.2f}  주말 {c[1]:+.2f}  절편 {c[2]:5.2f}  손실 {mse(c, A, y):6.2f}")
    c = fit(X, y)
    print(f"lstsq      기온 {c[0]:+.2f}  주말 {c[1]:+.2f}  절편 {c[2]:5.2f}  손실 {mse(c, A, y):6.2f}")
