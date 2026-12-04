import numpy as np

from compare import rmse
from models import Line, Pipe
from poly import Powers
from report import load
from xy import make_xy


def errors(d, X, y, tr, te):                     # d차 곡선 → 배운 오차 · 시험 오차
    m = Pipe(Powers(d), Line()).fit(X[tr], y[tr])
    return rmse(m.predict(X[tr]), y[tr]), rmse(m.predict(X[te]), y[te])


if __name__ == "__main__":
    X, y = make_xy(load()[0], "americano")
    tr = np.arange(len(y)) < 10                  # 앞 10일로 배우고 뒤 50일로 시험
    print("차수   배운 오차      시험 오차")
    for d in range(1, 8):
        a, b = errors(d, X, y, tr, ~tr)
        print(f"{d:>3}   {a:6.1f}잔  {b:12,.1f}잔")
