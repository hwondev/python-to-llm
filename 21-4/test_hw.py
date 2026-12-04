import numpy as np

import leak
from fill import fill_by
from leak import fit
from table import read_csv

t = read_csv("cafe.csv")


def test_weekday_fill_is_friday_mean():          # 같은 요일 = 그 요일 기온들의 평균
    filled = fill_by(t, "weekday", "temp")
    fri = t[(t["weekday"] == "fri") & ~np.isnan(t["temp"])]["temp"]
    assert np.isclose(filled[(t["day"] == 26) & (t["menu"] == "tea")][0], fri.mean())


def test_tea_slope_is_negative():                # 더우면 차는 덜 팔려요
    tea = leak.t[leak.t["menu"] == "tea"]
    w, b = fit(tea["temp"], tea["cups"])
    assert w < 0
