import numpy as np

from report import load
from xy import make_xy


def gap(t, y, c):                                # c에서 가장 가까운 날까지 (틀리면 음수)
    return np.min(y * (t - c))


if __name__ == "__main__":
    X, cups = make_xy(load()[0], "americano")
    wd = X[:, 1] == 0                            # 평일만
    t, y = X[wd, 0], np.where(cups[wd] >= 50, 1, -1)
    lo, hi = t[y == -1].max(), t[y == 1].min()   # 한가 쪽 끝 · 바쁨 쪽 끝
    print(f"평일 {len(t)}일 · 한가 쪽 끝 {lo}도 · 바쁨 쪽 끝 {hi}도")
    for c in (26.8, 27.1, 27.3, 27.5, 27.7, 27.9):
        print(f"{c}도 이상 → 바쁨 · 가장 가까운 날까지 {gap(t, y, c):+.1f}도")
    print(f"가장 넓은 길 · 한가운데 {(lo + hi) / 2}도 · 양쪽으로 {(hi - lo) / 2}도")
