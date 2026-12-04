import numpy as np

from compare import rmse
from cvpick import cv_table, one_se, poly
from models import Pipe
from poly import Powers
from report import load
from ridge import Ridge
from xy import make_xy


def ridge7(lam):                                 # 7차 곡선 + 벌점 λ
    return lambda: Pipe(Powers(7), Ridge(lam))


if __name__ == "__main__":
    X, y = make_xy(load()[0], "americano")
    dev = np.arange(len(y)) < 48
    lams = (100, 10, 1, 0.1, 0.01, 0)            # 벌점이 센(단순한) 것부터
    tab = cv_table({lam: ridge7(lam) for lam in lams}, X[dev], y[dev])
    for lam, (m, s) in tab.items():
        print(f"λ {lam:>4}   평균 {m:.2f}잔 ± {s:.2f}")
    best, simple = one_se(tab)
    print(f"평균이 가장 작은 λ {best} · 규칙으로 고른 λ {simple}")
    for name, make in ((f"λ {simple}", ridge7(simple)), ("1차 직선", poly(1))):
        m = make().fit(X[dev], y[dev])
        print(f"   {name} 테스트 오차 {rmse(m.predict(X[~dev]), y[~dev]):.2f}잔")
