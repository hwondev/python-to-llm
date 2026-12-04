import numpy as np

from hw import ame, t, weekend


def test_weekend_sells_more():                   # 주말이 평일보다 많이 팔려요
    assert t[weekend & ame]["cups"].mean() > t[~weekend & ame]["cups"].mean()


def test_blank_days():                           # 기온 빈칸 4줄 = 26 · 36 · 40 · 46일
    assert list(t[np.isnan(t["temp"])]["day"]) == [26, 36, 40, 46]
