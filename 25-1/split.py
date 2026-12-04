import numpy as np

from compare import rmse
from models import Line, Pipe
from poly import Powers
from report import load
from xy import make_xy


def split(n, a, b):                              # 배우기 · 검증 · 테스트 날 나누기
    day = np.arange(n)
    return day < a, (day >= a) & (day < b), day >= b


def choose(X, y, tr, va, degrees=range(1, 8)):   # 검증 오차가 가장 작은 차수
    val = {}
    for d in degrees:
        m = Pipe(Powers(d), Line()).fit(X[tr], y[tr])
        val[d] = rmse(m.predict(X[va]), y[va])
    return min(val, key=val.get), val


if __name__ == "__main__":
    X, y = make_xy(load()[0], "americano")
    tr, va, te = split(len(y), 36, 48)           # 36일 · 12일 · 12일
    best, val = choose(X, y, tr, va)
    for d, v in val.items():
        print(f"{d}차  검증 오차 {v:.2f}잔" + ("  ← 가장 작아요" if d == best else ""))
    m = Pipe(Powers(best), Line()).fit(X[tr], y[tr])
    print(f"{best}차로 정하고 테스트는 딱 한 번 → {rmse(m.predict(X[te]), y[te]):.2f}잔")
