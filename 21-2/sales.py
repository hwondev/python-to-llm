import numpy as np

from make_cafe import DAYS
from table import group, join, read_csv

if __name__ == "__main__":
    t = read_csv("cafe.csv")
    for menu, m in group(t, "menu", "cups").items():
        print(f"{menu:>9}  하루 평균 {m:.1f}잔")
    total = group(t, "weekday", "cups", np.sum)  # 요일마다 합
    mean = group(t, "weekday", "cups")           # 요일마다 평균
    print("합  ", " ".join(f"{d} {total[d]:.0f}" for d in DAYS))
    print("평균", " ".join(f"{d} {mean[d]:.1f}" for d in DAYS))
    t = join(t, read_csv("prices.csv"), "menu")
    t.cols["sales"] = t["cups"] * t["price"]     # 잔 수 × 가격 = 매출
    t.show(3)
    for menu, s in group(t, "menu", "sales", np.sum).items():
        print(f"{menu:>9}  매출 {s:>10,.0f}원")
    print(f"두 달 매출 {t['sales'].sum():,.0f}원")
