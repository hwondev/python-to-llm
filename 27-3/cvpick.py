import numpy as np

from compare import rmse
from evaluate import cross_val
from models import Line, Pipe
from poly import Powers
from report import load
from xy import make_xy


def cv_table(makers, X, y, k=4):                 # 후보마다 k번 시험 → 평균 · 표준오차
    tab = {}
    for name, make in makers.items():
        e = cross_val(make, X, y, rmse, k)
        tab[name] = (e.mean(), e.std() / np.sqrt(k))
    return tab


def one_se(tab):                                 # 1-표준오차 규칙 · 후보는 단순한 것부터
    best = min(tab, key=lambda n: tab[n][0])
    line = tab[best][0] + tab[best][1]           # 가장 좋은 평균 + 표준오차
    return best, next(n for n in tab if tab[n][0] <= line)


def poly(d):                                     # d차 곡선을 새로 만드는 함수
    return lambda: Pipe(Powers(d), Line())


if __name__ == "__main__":
    X, y = make_xy(load()[0], "americano")
    dev = np.arange(len(y)) < 48                 # 앞 48일로 고르고 · 뒤 12일은 테스트
    tab = cv_table({d: poly(d) for d in range(1, 8)}, X[dev], y[dev])
    for d, (m, s) in tab.items():
        print(f"{d}차   평균 {m:.2f}잔 ± {s:.2f}")
    best, simple = one_se(tab)
    print(f"평균이 가장 작은 {best}차 · 규칙으로 고른 {simple}차")
    for d in (best, simple):
        m = poly(d)().fit(X[dev], y[dev])
        print(f"   {d}차 테스트 오차 {rmse(m.predict(X[~dev]), y[~dev]):.2f}잔")
