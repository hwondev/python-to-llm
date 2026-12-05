import numpy as np

from cvpred import cv_proba
from knn import KNN, dist
from models import Pipe, Scaler
from report import load
from roc import auc, roc_points
from xy import make_xy

if __name__ == "__main__":
    X, cups = make_xy(load()[0], "americano")
    y = (cups >= 50).astype(float)
    q = np.array([[25.0, 1.0]])                  # 새 날 — 25도 · 주말
    s = Scaler().fit(X)
    for name, A, B in (("그대로", X, q), ("표준화", s.transform(X), s.transform(q))):
        near = np.argsort(dist(B, A)[0], kind="stable")[:5]
        print(f"{name} 가까운 5일 → 바쁠 확률 {y[near].mean():.1f}")
        for i in near:
            print(f"   {X[i, 0]:.1f}도 {'주말' if X[i, 1] else '평일'} {cups[i]:.0f}잔")
    raw, scaled = lambda: KNN(5), lambda: Pipe(Scaler(), KNN(5))
    for name, make in (("그대로", raw), ("표준화", scaled)):
        print(f"{name} k 5 · 넓이 {auc(roc_points(cv_proba(make, X, y), y)):.3f}")
