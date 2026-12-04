import numpy as np

from report import load


def make_xy(t, menu):                            # 특징 X (기온 · 주말) · 타깃 y (잔 수)
    a = t[t["menu"] == menu]
    X = np.column_stack([a["temp"], a["weekend"]])
    return X, a["cups"]


if __name__ == "__main__":
    t, _ = load()
    X, y = make_xy(t, "americano")
    print("X 모양", X.shape, "· y 모양", y.shape)
    for x, c in zip(X[:7], y[:7]):              # 맨 앞 일주일
        print(f"   기온 {x[0]:4.1f}  주말 {x[1]:.0f}  →  {c:.0f}잔")
