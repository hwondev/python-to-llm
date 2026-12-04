import numpy as np

from linreg import fit, predict
from report import load
from xy import make_xy


def rmse(y_hat, y):
    return np.sqrt(np.mean((y_hat - y) ** 2))


if __name__ == "__main__":
    t, _ = load()
    for m in np.unique(t["menu"]):
        X, y = make_xy(t, m)
        tr = np.arange(len(y)) < 40              # 앞 40일로 배우고 뒤 20일로 시험
        one = fit(X[tr, :1], y[tr])              # 기온만
        two = fit(X[tr], y[tr])                  # 기온 + 주말
        e1 = rmse(predict(one, X[~tr, :1]), y[~tr])
        e2 = rmse(predict(two, X[~tr]), y[~tr])
        print(f"{m:>9}  시험 오차  기온만 {e1:.2f}잔 → 기온 + 주말 {e2:.2f}잔")
