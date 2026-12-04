import numpy as np

from compare import rmse
from models import Line, Pipe
from overfit import errors
from poly import Powers
from report import load
from split import choose, split
from xy import make_xy

if __name__ == "__main__":
    t = load()[0]
    X, y = make_xy(t, "americano")
    day = np.arange(len(y))
    a, b = errors(7, X, y, day < 20, day >= 20)             # ① 앞 20일로 배우기
    print(f"① 20일로 배운 7차  배운 오차 {a:.1f}잔 · 시험 오차 {b:.1f}잔")
    X, y = make_xy(t, "latte")                               # ② 라테로 나누기
    tr, va, te = split(len(y), 36, 48)
    best, val = choose(X, y, tr, va)
    print(f"② 라테 검증 오차  1차 {val[1]:.3f} · {best}차 {val[best]:.3f} → {best}차")
    for d in (best, 1):
        m = Pipe(Powers(d), Line()).fit(X[tr], y[tr])
        print(f"   {d}차로 정하면 테스트 오차 {rmse(m.predict(X[te]), y[te]):.2f}잔")
