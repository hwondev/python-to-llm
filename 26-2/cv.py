import numpy as np

from compare import rmse
from linreg import fit, predict
from report import load
from xy import make_xy


def folds(n, k):                                 # 날짜 순서대로 k묶음 — 묶음 번호 0 ~ k−1
    return np.arange(n) * k // n


def cv_rmse(X, y, k=5):                          # 묶음마다 한 번씩 시험, 나머지로 배우기
    f = folds(len(y), k)
    errs = []
    for i in range(k):
        te = f == i
        coef = fit(X[~te], y[~te])
        errs.append(rmse(predict(coef, X[te]), y[te]))
    return np.array(errs)


if __name__ == "__main__":
    t, _ = load()
    for m in np.unique(t["menu"]):
        X, y = make_xy(t, m)
        one, two = cv_rmse(X[:, :1], y), cv_rmse(X, y)
        print(f"{m:>9}  기온만      {np.round(one, 1)}  평균 {one.mean():.2f}")
        print(f"{'':>9}  기온 + 주말 {np.round(two, 1)}  평균 {two.mean():.2f}")
