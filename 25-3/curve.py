import numpy as np

from cvpred import cv_proba
from models import Logistic, Pipe, Scaler
from report import load
from roc import auc, pair_auc, roc_points
from xy import make_xy

if __name__ == "__main__":
    X, cups = make_xy(load()[0], "americano")
    y = (cups >= 50).astype(float)
    p = cv_proba(lambda: Pipe(Scaler(), Logistic()), X, y)
    for th in (0.7, 0.5, 0.3):                   # 23-4의 세 기준 — 곡선 위의 세 점
        h = p >= th
        fpr, tpr = np.mean(h[y == 0]), np.mean(h[y == 1])
        print(f"기준 {th}   FPR {fpr:.2f} · TPR {tpr:.2f}")
    pts = roc_points(p, y)
    print(f"점 {len(pts)}개 · 넓이 {auc(pts):.3f} · 쌍으로 견주면 {pair_auc(p, y):.3f}")
