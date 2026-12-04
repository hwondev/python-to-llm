from cvpred import cv_proba
from models import Logistic, Majority, Pipe, Scaler
from pr import counts, precision, recall
from report import load
from xy import make_xy

if __name__ == "__main__":
    X, cups = make_xy(load()[0], "americano")
    y = (cups >= 55).astype(float)                          # ① 55잔 이상 — 더 드문 날
    print(f"① 바쁜 날 {int(y.sum())}일 / {len(y)}일")
    models = {"많은 쪽 찍기": Majority, "로지스틱": lambda: Pipe(Scaler(), Logistic())}
    for name, make in models.items():
        tp, fp, fn, tn = counts((cv_proba(make, X, y) >= 0.5).astype(float), y)
        acc, pr, rc = (tp + tn) / len(y), precision(tp, fp), recall(tp, fn)
        print(f"   {name:<7} 정확도 {acc:.0%} · 정밀도 {pr:.2f} · 재현율 {rc:.2f}")
    tp, fp, fn = 8, 10 - 8, 12 - 8                           # ② 10일 중 8일 · 바쁜 날 12일
    print(f"② 정밀도 {precision(tp, fp):.2f} · 재현율 {recall(tp, fn):.2f}")
