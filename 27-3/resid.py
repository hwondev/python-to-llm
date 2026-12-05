import numpy as np

from linreg import fit, predict
from make_cafe import DAYS
from report import load
from xy import make_xy


def residuals(coef, X, y):                       # 잔차 = 정답 − 예측 (줄마다 하나)
    return y - predict(coef, X)


if __name__ == "__main__":
    t, _ = load()
    X, y = make_xy(t, "americano")
    wkend = X[:, 1] == 1
    for name, F in (("기온만     ", X[:, :1]), ("기온 + 주말", X)):
        r = residuals(fit(F, y), F, y)
        split = f"주말 {r[wkend].mean():+.2f}  평일 {r[~wkend].mean():+.2f}"
        print(f"{name}  잔차 평균 {r.mean():+.2f}  표준편차 {r.std():.2f}  {split}")
    r = residuals(fit(X, y), X, y)
    days = t[t["menu"] == "americano"]["weekday"]
    by_day = [f"{d} {r[days == d].mean():+.1f}" for d in DAYS]
    print("요일마다 잔차 평균", " · ".join(by_day))
