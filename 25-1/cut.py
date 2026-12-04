from cvpred import cv_proba
from models import Logistic, Pipe, Scaler
from pr import counts, precision, recall
from report import load
from xy import make_xy

if __name__ == "__main__":
    X, cups = make_xy(load()[0], "americano")
    y = (cups >= 50).astype(float)
    p = cv_proba(lambda: Pipe(Scaler(), Logistic()), X, y)
    for th in (0.7, 0.5, 0.3):                   # 확률이 기준 이상이면 바쁘다고 해요
        tp, fp, fn, tn = counts((p >= th).astype(float), y)
        pr, rc = precision(tp, fp), recall(tp, fn)
        print(f"기준 {th}  부른 날 {tp + fp:>2}일 · 정밀도 {pr:.2f} · 재현율 {rc:.2f}")
