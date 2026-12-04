import numpy as np

from table import group, join, read_csv

t = read_csv("cafe.csv")
p = read_csv("prices.csv")


def test_group_equals_mask():                    # 묶어서 평균 = 골라서 평균
    tea = t[t["menu"] == "tea"]["cups"].mean()
    assert group(t, "menu", "cups")["tea"] == tea


def test_join_lines_up_prices():                 # 메뉴마다 가격이 제자리에
    j = join(t, p, "menu")
    assert len(j) == 180 and (j[j["menu"] == "latte"]["price"] == 4500).all()


def test_group_sums_add_up():                    # 메뉴별 합을 더하면 전체 합
    by_menu = group(t, "menu", "cups", np.sum)
    assert sum(by_menu.values()) == t["cups"].sum()
