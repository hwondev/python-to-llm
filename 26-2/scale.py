import numpy as np

from gdreg import gd
from linreg import add_ones, fit
from report import load
from xy import make_xy


def standardize(X):                              # 열마다 평균 0 · 표준편차 1로
    mu, sd = X.mean(axis=0), X.std(axis=0)
    return (X - mu) / sd, mu, sd


def unscale(coef, mu, sd):                       # 표준화 계수 → 원래 단위 기울기와 절편
    w = coef[:-1] / sd
    b = coef[-1] - np.sum(w * mu)
    return np.append(w, b)


if __name__ == "__main__":
    t, _ = load()
    X, y = make_xy(t, "americano")
    Z, mu, sd = standardize(X)
    print("열 평균", np.round(mu, 2), " 표준편차", np.round(sd, 2))
    for steps in (1, 10, 100):
        c = gd(add_ones(Z), y, 0.1, steps)
        w_temp, w_end, b = unscale(c, mu, sd)
        print(f"{steps:>3}걸음  표준화 {np.round(c, 2)}  →  기온 {w_temp:+.2f}  주말 {w_end:+.2f}  절편 {b:5.2f}")
    w_temp, w_end, b = fit(X, y)
    print(f"lstsq{'→':>33}  기온 {w_temp:+.2f}  주말 {w_end:+.2f}  절편 {b:5.2f}")
