from cvpred import cv_proba
from forest import Forest
from report import load
from roc import auc, roc_points
from tree import Tree
from xy import make_xy


def score(make, X, y):                           # 처음 보는 날 맞힌 비율 · 넓이
    p = cv_proba(make, X, y)
    return f"처음 보는 날 {((p >= 0.5) == y).mean():.0%} · 넓이 {auc(roc_points(p, y)):.3f}"


if __name__ == "__main__":
    X, cups = make_xy(load()[0], "americano")
    y = (cups >= 50).astype(float)
    print(f"나무 하나 · {score(lambda: Tree(depth=99), X, y)}")
    print(f"흔들기만 50그루 · {score(lambda: Forest(50, draw=False), X, y)}")
    for n in (1, 5, 10, 25, 50, 100):
        print(f"숲 {n:>3}그루 · {score(lambda: Forest(n), X, y)}")
