import numpy as np

from cvpred import cv_proba
from models import Logistic, Majority, Pipe, Scaler
from report import load
from roc import auc, pair_auc, roc_points
from xy import make_xy

if __name__ == "__main__":
    X, cups = make_xy(load()[0], "americano")
    y = (cups >= 55).astype(float)                          # ① 55잔 이상
    logit = lambda: Pipe(Scaler(), Logistic())
    for name, make, Z in (("기온 + 주말", logit, X), ("기온만", logit, X[:, :1]),
                          ("주말만", logit, X[:, 1:]), ("많은 쪽 찍기", Majority, X)):
        print(f"① {name:<8} 넓이 {auc(roc_points(cv_proba(make, Z, y), y)):.3f}")
    p = np.array([0.9, 0.7, 0.3, 0.6, 0.4])                 # ② 바쁜 날 셋 · 한가한 날 둘
    print(f"② 넓이 {pair_auc(p, np.array([1.0, 1, 1, 0, 0])):.2f}")
