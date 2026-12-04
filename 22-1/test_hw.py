import numpy as np

from report import load
from table import group

t, _ = load()


def test_four_bands_rise():                      # 구간이 넷이어도 더울수록 늘어요
    t.cols["band"] = np.digitize(t["temp"], [18, 22, 26])
    g = group(t[t["menu"] == "americano"], "band", "cups")
    assert list(g) == [0, 1, 2, 3] and g[0] < g[1] < g[2] < g[3]


def test_price_is_constant_per_menu():           # 한 메뉴 안에서 가격은 하나뿐
    for m in np.unique(t["menu"]):
        assert len(np.unique(t[t["menu"] == m]["price"])) == 1
