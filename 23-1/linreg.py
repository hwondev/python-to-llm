import numpy as np

from report import load
from xy import make_xy


def add_ones(X):                                 # 맨 끝에 1 열 → 절편 자리
    return np.column_stack([X, np.ones(len(X))])


def fit(X, y):                                   # 최소제곱 — 특징 몇 개든 같아요
    coef, *_ = np.linalg.lstsq(add_ones(X), y)
    return coef                                  # [특징마다 기울기 …, 절편]


def predict(coef, X):
    return add_ones(X) @ coef


if __name__ == "__main__":
    t, _ = load()
    for m in np.unique(t["menu"]):
        w_temp, w_end, b = fit(*make_xy(t, m))
        print(f"{m:>9}  기온 {w_temp:+.2f}  주말 {w_end:+.2f}  절편 {b:5.2f}")
