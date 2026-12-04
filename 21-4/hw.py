import numpy as np

import leak
from fill import fill_by
from leak import fit, rmse
from table import read_csv

if __name__ == "__main__":
    t = read_csv("cafe.csv")
    by_day, by_wd = fill_by(t, "day", "temp"), fill_by(t, "weekday", "temp")
    for i in np.where(np.isnan(t["temp"]))[0]:   # ① 같은 날 vs 같은 요일
        print(f"① {t['day'][i]:>2g}일 {t['weekday'][i]}  같은 날 {by_day[i]:.1f}"
              f"  같은 요일 {by_wd[i]:.1f}")
    tea = leak.t[leak.t["menu"] == "tea"]       # ② 아메리카노 대신 차
    train, test = tea[tea["day"] <= 40], tea[tea["day"] > 40]
    w, b = fit(train["temp"], train["cups"])
    err = rmse(w, b, test["temp"], test["cups"])
    print(f"② tea  w = {w:.2f}  b = {b:.2f}  시험 오차 {err:.2f}잔")
