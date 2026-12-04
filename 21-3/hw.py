import numpy as np

from table import group, join, read_csv

t = read_csv("cafe.csv")
p = read_csv("prices.csv")

if __name__ == "__main__":
    hot = t[t["temp"] >= 25]                     # 25도 이상인 줄만
    for menu, m in group(hot, "menu", "cups").items():
        print(f"① 25도 이상 {menu:>9} {m:.1f}잔")
    p.cols["price"] = np.where(p["menu"] == "latte", 5000.0, p["price"])
    j = join(t, p, "menu")
    print(f"② 라떼 5000원  두 달 매출 {(j['cups'] * j['price']).sum():,.0f}원")
