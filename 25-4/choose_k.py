from cvpred import cv_proba
from knn import KNN
from models import Pipe, Scaler
from report import load
from roc import auc, roc_points
from xy import make_xy

if __name__ == "__main__":
    X, cups = make_xy(load()[0], "americano")
    y = (cups >= 50).astype(float)
    for k in (1, 3, 5, 9, 15, 45):
        make = lambda: Pipe(Scaler(), KNN(k))   # 만들자마자 부르니 k는 이번 값
        p = cv_proba(make, X, y)
        seen = (make().fit(X, y).predict(X) == y).mean()
        new, area = ((p >= 0.5) == y).mean(), auc(roc_points(p, y))
        print(f"k {k:>2}   배운 날 {seen:.0%} · 처음 보는 날 {new:.0%} · 넓이 {area:.3f}")
