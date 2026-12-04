import csv

import numpy as np

DAYS = ["mon", "tue", "wed", "thu", "fri", "sat", "sun"]
BASE = {"americano": 40, "latte": 25, "tea": 15}     # 22도 평일의 잔 수
HEAT = {"americano": 1.5, "latte": 0.5, "tea": -1.0}  # 1도 오를 때 늘어남


def make_rows(days=60, seed=0):
    rng = np.random.default_rng(seed)
    rows = []
    for d in range(days):
        weekday = DAYS[d % 7]
        temp = round(rng.normal(22, 5), 1)       # 그날 기온
        weekend = 8 if weekday in ("sat", "sun") else 0
        for menu in BASE:
            cups = BASE[menu] + HEAT[menu] * (temp - 22) + weekend
            cups = max(0, round(cups + rng.normal(0, 3)))
            rows.append({"day": d + 1, "weekday": weekday,
                         "menu": menu, "temp": temp, "cups": cups})
    for i in rng.choice(len(rows), 4, replace=False):
        rows[i]["temp"] = ""                     # 기온을 못 적은 칸 4개
    return rows


if __name__ == "__main__":
    rows = make_rows()
    with open("cafe.csv", "w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=rows[0])
        w.writeheader()
        w.writerows(rows)
    print(f"cafe.csv 저장 · {len(rows)}줄")
