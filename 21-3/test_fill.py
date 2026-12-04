import numpy as np

from fill import fill_by, fill_mean
from leak import fit, rmse, test, train
from table import read_csv

t = read_csv("cafe.csv")


def test_fill_by_day_matches_same_day():         # 같은 날 다른 메뉴의 기온과 같아요
    filled = fill_by(t, "day", "temp")
    assert not np.isnan(filled).any()
    assert filled[t["day"] == 26][0] == filled[t["day"] == 26][2]


def test_fill_mean_uses_nanmean():               # 빈칸 자리에 전체 평균
    filled = fill_mean(t["temp"])
    assert np.isclose(filled[np.isnan(t["temp"])], np.nanmean(t["temp"])).all()


def test_leak_is_too_good():                     # 정답에서 만든 열은 시험 오차가 0
    w, b = fit(train["sales"], train["cups"])
    assert rmse(w, b, test["sales"], test["cups"]) < 1e-6
    w, b = fit(train["temp"], train["cups"])
    assert rmse(w, b, test["temp"], test["cups"]) > 1
