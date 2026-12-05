import numpy as np

from cvpred import cv_proba
from models import Majority
from question import best_cut
from report import load
from roc import auc, roc_points
from xy import make_xy


class Stump:                                     # 질문 하나짜리 나무 — 가장 좋은 질문 하나
    def fit(self, X, y):
        cands = [best_cut(X[:, j], y) + (j,) for j in range(X.shape[1])]
        self.c, _, self.j = max(cands, key=lambda b: b[1])
        yes = X[:, self.j] >= self.c
        self.p = y[yes].mean(), y[~yes].mean()   # 예 쪽 · 아니오 쪽 바쁜 날 비율
        return self

    def proba(self, X):                          # 답에 따라 두 비율 중 하나
        return np.where(X[:, self.j] >= self.c, *self.p)

    def predict(self, X):
        return (self.proba(X) >= 0.5).astype(float)


if __name__ == "__main__":
    X, cups = make_xy(load()[0], "americano")
    y = (cups >= 50).astype(float)
    s = Stump().fit(X, y)
    name = ["기온", "주말"][s.j]
    print(f"고른 질문 {name} {s.c:g} 이상? → 예 {s.p[0]:.2f} · 아니오 {s.p[1]:.2f}")
    for name, make in (("질문 하나", Stump), ("많은 쪽 찍기", Majority)):
        p = cv_proba(make, X, y)
        acc, area = ((p >= 0.5) == y).mean(), auc(roc_points(p, y))
        print(f"{name} → 처음 보는 날 {acc:.0%} · 넓이 {area:.3f}")
