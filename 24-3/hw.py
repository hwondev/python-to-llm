import numpy as np

from impurity import entropy, gain
from question import best_cut
from report import load
from xy import make_xy

if __name__ == "__main__":
    X, cups = make_xy(load()[0], "americano")
    y = (cups >= 55).astype(float)                          # ① 55잔 이상
    c, g = best_cut(X[:, 0], y)
    wk = gain(y, X[:, 1] == 1)
    print(f"① 처음 {entropy(y):.3f} · 주말? {wk:.3f} · {c:g}도 이상? {g:.3f}")
    y8 = np.array([1.0, 1, 1, 1, 0, 0, 0, 0])                # ② 여덟 날 · 바쁨 넷
    a = np.array([1, 1, 1, 0, 1, 0, 0, 0], bool)             # A — 4일(바쁨 3) | 4일(바쁨 1)
    b = np.array([1, 1, 0, 0, 0, 0, 0, 0], bool)             # B — 2일(바쁨 2) | 6일(바쁨 2)
    print(f"② A {gain(y8, a):.3f} · B {gain(y8, b):.3f}")
