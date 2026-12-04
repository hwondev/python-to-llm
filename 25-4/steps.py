from boost import Boost
from cvpred import cv_proba
from report import load
from roc import auc, roc_points
from xy import make_xy

if __name__ == "__main__":
    X, cups = make_xy(load()[0], "americano")
    y = (cups >= 50).astype(float)
    for n in (1, 2, 3, 5, 10, 20, 50, 100):
        p = cv_proba(lambda: Boost(n), X, y)     # 만들자마자 부르니 n은 이번 값
        seen = (Boost(n).fit(X, y).predict(X) == y).mean()
        new = ((p >= 0.5) == y).mean()
        print(f"그루터기 {n:>3} · 배운 날 {seen:.0%} · 처음 보는 날 {new:.0%} · "
              f"넓이 {auc(roc_points(p, y)):.3f}")
