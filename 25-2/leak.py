import numpy as np

from fill import fill_by
from table import join, read_csv


def fit(x, y):                                   # 직선 y ≈ w·x + b (최소제곱)
    A = np.column_stack([x, np.ones_like(x)])
    (w, b), *_ = np.linalg.lstsq(A, y)
    return w, b


def rmse(w, b, x, y):                            # 어긋남의 크기 — 제곱 평균의 제곱근
    return np.sqrt(np.mean((w * x + b - y) ** 2))


t = read_csv("cafe.csv")
t.cols["temp"] = fill_by(t, "day", "temp")
t = join(t, read_csv("prices.csv"), "menu")
t.cols["sales"] = t["cups"] * t["price"]         # 잔 수에서 계산한 열
a = t[t["menu"] == "americano"]
train, test = a[a["day"] <= 40], a[a["day"] > 40]  # 앞 40일로 배우고 뒤 20일로 시험

if __name__ == "__main__":
    for col in ("temp", "sales"):
        w, b = fit(train[col], train["cups"])
        err = rmse(w, b, test[col], test["cups"])
        print(f"{col:>5}로 맞히기  w = {w:.6f}  b = {b:6.2f}  시험 오차 {err:.2f}잔")
