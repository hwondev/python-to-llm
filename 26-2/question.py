import numpy as np

from impurity import entropy, gain
from report import load
from xy import make_xy


def best_cut(x, y):                              # 모든 자리에서 잘라 보기
    t = np.unique(x)                             # 겹치지 않게 정렬한 값
    cuts = (t[:-1] + t[1:]) / 2                  # 이웃한 두 값의 한가운데
    gains = [gain(y, x >= c) for c in cuts]
    i = int(np.argmax(gains))                    # 가장 많이 줄인 자리 — 같으면 앞쪽
    return float(cuts[i]), gains[i]


def wrong(y):                                    # 많은 쪽으로 찍으면 틀리는 날 수
    return min(y.sum(), len(y) - y.sum())


def show(name, y, yes):                          # 이득 · 틀린 날 · 쪽마다 바쁜 날
    a, b = y[yes], y[~yes]
    print(f"이득 {gain(y, yes):.3f} · 틀림 {wrong(a) + wrong(b):>2.0f} · "
          f"예 {a.sum():>2.0f}/{len(a):<2} · 아니오 {b.sum():>2.0f}/{len(b):<2} · {name}")


if __name__ == "__main__":
    X, cups = make_xy(load()[0], "americano")
    y = (cups >= 50).astype(float)
    print(f"처음 섞임 {entropy(y):.3f} · 틀림 {wrong(y):.0f} · 바쁨 {y.sum():.0f}/{len(y)}")
    show("주말?", y, X[:, 1] == 1)
    show("20도 이상?", y, X[:, 0] >= 20)
    c, g = best_cut(X[:, 0], y)
    show(f"{c:g}도 이상?", y, X[:, 0] >= c)
