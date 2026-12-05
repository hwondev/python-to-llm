from boost import Boost
from cvpred import cv_proba
from forest import Forest
from knn import KNN
from models import Logistic, Pipe, Scaler
from report import load
from roc import auc, roc_points
from tree import Tree
from xy import make_xy

if __name__ == "__main__":
    X, cups = make_xy(load()[0], "americano")
    y = (cups >= 50).astype(float)
    makes = {"로지스틱": lambda: Pipe(Scaler(), Logistic()),
             "kNN k 3": lambda: Pipe(Scaler(), KNN(3)),
             "나무 깊이 3": lambda: Tree(depth=3), "숲 50그루": Forest,
             "부스팅 10": Boost}
    for name, make in makes.items():
        p = cv_proba(make, X, y)
        print(f"{name} · 처음 보는 날 {((p >= 0.5) == y).mean():.0%} · "
              f"넓이 {auc(roc_points(p, y)):.3f}")
