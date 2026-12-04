import numpy as np

from hw import p, t
from table import group, join


def test_hot_days_flip_menus():                  # 더운 날: 아메리카노 ↑ · 차 ↓
    hot = group(t[t["temp"] >= 25], "menu", "cups")
    all_days = group(t, "menu", "cups")
    assert hot["americano"] > all_days["americano"] and hot["tea"] < all_days["tea"]


def test_latte_5000():                           # 라떼 500원 오르면 매출 = 원래 + 500 × 라떼 잔 수
    j = join(t, p, "menu")
    price = np.where(j["menu"] == "latte", 5000.0, j["price"])
    latte = t[t["menu"] == "latte"]["cups"].sum()
    assert (j["cups"] * price).sum() == 20_876_500 + 500 * latte == 21_664_000
