from cvpred import cv_proba
from models import Logistic, Majority, Pipe, Scaler
from report import load
from roc import auc, roc_points
from xy import make_xy

if __name__ == "__main__":
    X, cups = make_xy(load()[0], "americano")
    y = (cups >= 50).astype(float)
    logit = lambda: Pipe(Scaler(), Logistic())
    for name, make, Z in (("기온 + 주말", logit, X), ("기온만", logit, X[:, :1]),
                          ("주말만", logit, X[:, 1:]), ("많은 쪽 찍기", Majority, X)):
        print(f"{name:<8} 넓이 {auc(roc_points(cv_proba(make, Z, y), y)):.3f}")
