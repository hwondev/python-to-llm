from cvpred import cv_proba
from models import Logistic, Majority, Pipe, Scaler
from pr import counts
from report import load
from xy import make_xy

if __name__ == "__main__":
    X, cups = make_xy(load()[0], "americano")
    y = (cups >= 50).astype(float)               # 알바를 더 부를 날 — 50잔 이상
    print(f"바쁜 날 {int(y.sum())}일 / {len(y)}일")
    models = {"많은 쪽 찍기": Majority, "로지스틱": lambda: Pipe(Scaler(), Logistic())}
    for name, make in models.items():
        h = (cv_proba(make, X, y) >= 0.5).astype(float)
        tp, fp, fn, tn = counts(h, y)
        acc = (tp + tn) / len(y)                 # 맞힌 날의 비율
        print(f"{name:<7} 정확도 {acc:.0%} · TP {tp:>2} · FP {fp} · FN {fn:>2} · TN {tn}")
