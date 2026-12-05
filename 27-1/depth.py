from cvpred import cv_proba
from grow import leaves
from report import load
from roc import auc, roc_points
from tree import Tree
from xy import make_xy

if __name__ == "__main__":
    X, cups = make_xy(load()[0], "americano")
    y = (cups >= 50).astype(float)
    for d in (1, 2, 3, 4, 5, 99):
        t = Tree(depth=d).fit(X, y)
        p = cv_proba(lambda: Tree(depth=d), X, y)          # 만들자마자 부르니 d는 이번 값
        seen, new = (t.predict(X) == y).mean(), ((p >= 0.5) == y).mean()
        print(f"깊이 {d:>2} · 잎 {leaves(t.root)} · 배운 날 {seen:.0%} · "
              f"처음 보는 날 {new:.0%} · 넓이 {auc(roc_points(p, y)):.3f}")
