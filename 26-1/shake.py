import numpy as np

from forest import bootstrap
from grow import NAME, leaves
from report import load
from tree import Tree
from xy import make_xy

if __name__ == "__main__":
    X, cups = make_xy(load()[0], "americano")
    y = (cups >= 50).astype(float)
    rng = np.random.default_rng(0)
    day = np.array([[23.0, 1.0]])                # 23도 주말
    for k in range(5):
        i = bootstrap(rng, len(y))               # 예순 번 뽑기 — 겹치는 날이 생겨요
        t = Tree(depth=99).fit(X[i], y[i])
        r = t.root
        print(f"나무 {k + 1} · 다른 날 {len(np.unique(i))}일 · "
              f"첫 질문 {NAME[r['j']]} {r['c']:g} 이상? · 잎 {leaves(r)} · "
              f"23도 주말 {t.proba(day)[0]:.2f}")
