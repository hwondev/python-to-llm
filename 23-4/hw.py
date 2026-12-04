import numpy as np

from compare import rmse
from cvpick import cv_table, one_se, poly
from report import load
from xy import make_xy

if __name__ == "__main__":
    X, y = make_xy(load()[0], "tea")                         # ① 메뉴만 tea로
    dev = np.arange(len(y)) < 48
    tab = cv_table({d: poly(d) for d in range(1, 8)}, X[dev], y[dev])
    best, simple = one_se(tab)
    (m1, s1), m2 = tab[best], tab[simple][0]
    print(f"① 가장 작은 {best}차 {m1:.2f} ± {s1:.2f} · 규칙 {simple}차 {m2:.2f}")
    for d in (best, simple):
        m = poly(d)().fit(X[dev], y[dev])
        print(f"   {d}차 테스트 오차 {rmse(m.predict(X[~dev]), y[~dev]):.2f}잔")
    e = np.array([2.0, 4, 2, 4])                             # ② 묶음 오차 네 개
    m, sd = e.mean(), e.std()
    se = sd / np.sqrt(len(e))
    print(f"② 평균 {m:.1f} · 표준편차 {sd:.1f} · 표준오차 {se:.1f} · 선 {m + se:.1f}")
