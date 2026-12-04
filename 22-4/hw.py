import numpy as np

from cv import cv_rmse
from linreg import fit, predict
from report import load
from score import r2
from xy import make_xy

if __name__ == "__main__":
    t, _ = load()
    for k in (3, 10):                                       # ① 묶음 수 바꾸기
        two = [cv_rmse(*make_xy(t, m), k).mean() for m in np.unique(t["menu"])]
        print(f"① 묶음 {k:>2}개  기온 + 주말 평균 시험 오차", np.round(two, 2))
    X, y = make_xy(t, "americano")
    tr = np.arange(len(y)) < 40                             # ② 앞 40일 · 뒤 20일
    for name, F in (("기온만", X[:, :1]), ("기온 + 주말", X)):
        coef = fit(F[tr], y[tr])
        print(f"② {name:<7} 시험 R² {r2(predict(coef, F[~tr]), y[~tr]):.3f}")
