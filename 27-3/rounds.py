import numpy as np

from boost import weak
from grow import NAME
from report import load
from xy import make_xy

if __name__ == "__main__":
    X, cups = make_xy(load()[0], "americano")
    y = 2 * (cups >= 50) - 1
    w = np.full(len(y), 1 / len(y))
    for r in range(4):
        err, j, c, s = weak(X, y, w)
        a = 0.5 * np.log((1 - err) / err)
        h = np.where(X[:, j] >= c, s, -s)
        wrong = h != y
        w = w * np.exp(-a * y * h)
        w = w / w.sum()
        print(f"{r + 1}회 · {NAME[j]} {c:g} 이상? · 틀린 날 {wrong.sum()} · "
              f"틀림 {err:.3f} · 목소리 {a:.2f} · 틀린 날 무게 → {w[wrong].sum():.2f}")
