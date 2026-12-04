import numpy as np

from linreg import fit, predict
from report import load
from xy import make_xy


def r2(y_hat, y):                                # 결정 계수 — 평균만 쓸 때보다 오차 제곱합이 얼마나 줄었나
    return 1 - np.sum((y - y_hat) ** 2) / np.sum((y - y.mean()) ** 2)


if __name__ == "__main__":
    t, _ = load()
    for m in np.unique(t["menu"]):
        X, y = make_xy(t, m)
        one = r2(predict(fit(X[:, :1], y), X[:, :1]), y)
        two = r2(predict(fit(X, y), X), y)
        print(f"{m:>9}  R²  기온만 {one:.3f} → 기온 + 주말 {two:.3f}")
