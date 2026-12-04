import numpy as np

from cvpred import cv_proba
from grow import leaves
from report import load
from roc import auc, roc_points
from tree import Tree
from xy import make_xy

if __name__ == "__main__":
    X, cups = make_xy(load()[0], "americano")
    y = (cups >= 50).astype(float)
    for m in (1, 3, 5, 8):                                  # ① 깊이 99 · 잎 크기
        t = Tree(depth=99, min_leaf=m).fit(X, y)
        p = cv_proba(lambda: Tree(depth=99, min_leaf=m), X, y)
        print(f"① min_leaf {m} · 잎 {leaves(t.root)} · "
              f"처음 보는 날 {((p >= 0.5) == y).mean():.0%} · "
              f"넓이 {auc(roc_points(p, y)):.3f}")
    days = np.array([[26.0, 1], [23, 1], [30, 0]])          # ② 손으로 탄 세 날
    p = Tree(depth=3).fit(X, y).proba(days)
    print("② " + " · ".join(f"{v:.2f}" for v in p))
