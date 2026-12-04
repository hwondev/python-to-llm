import numpy as np

from fill import fill_by
from leak import fit
from table import group, join, read_csv


def load():                                      # 읽기 → 빈칸 → 합치기 → 새 열
    t = read_csv("cafe.csv")
    blank = int(np.isnan(t["temp"]).sum())
    t.cols["temp"] = fill_by(t, "day", "temp")
    t = join(t, read_csv("prices.csv"), "menu")
    t.cols["sales"] = t["cups"] * t["price"]
    t.cols["weekend"] = (t["weekday"] == "sat") | (t["weekday"] == "sun")
    t.cols["band"] = np.digitize(t["temp"], [20, 25])  # 0 · 1 · 2 구간 번호
    return t, blank


def menus(t):                                    # ① 메뉴마다 하루 평균 · 두 달 매출
    cups, sales = group(t, "menu", "cups"), group(t, "menu", "sales", np.sum)
    for m in cups:
        print(f"   {m:>9} {cups[m]:5.1f}잔 {sales[m]:>12,.0f}원")


def weekend(t):                                  # ② 주말 vs 평일
    for m in np.unique(t["menu"]):
        a = t[t["menu"] == m]
        print(f"   {m:>9} 주말 {a[a['weekend']]['cups'].mean():4.1f}"
              f"  평일 {a[~a['weekend']]['cups'].mean():4.1f}잔")


def bands(t):                                    # ③ 기온 구간마다
    for m in np.unique(t["menu"]):
        g = group(t[t["menu"] == m], "band", "cups")
        print(f"   {m:>9} " + " · ".join(f"{g[k]:4.1f}" for k in g))


def slopes(t):                                   # ④ 1도 오를 때 몇 잔
    for m in np.unique(t["menu"]):
        a = t[t["menu"] == m]
        w, b = fit(a["temp"], a["cups"])
        print(f"   {m:>9} {w:+.2f}잔")


if __name__ == "__main__":
    t, blank = load()
    days = len(np.unique(t["day"]))
    print(f"카페 리포트 · {days}일 · {len(t)}줄 · 기온 빈칸 {blank}칸 → 같은 날 값")
    parts = [("① 메뉴마다  하루 평균 · 두 달 매출", menus),
             ("② 주말 vs 평일", weekend),
             ("③ 기온  20도 미만 · 20~25도 · 25도 이상", bands),
             ("④ 1도 오를 때", slopes)]
    for title, part in parts:                    # 함수도 값이라 목록에 담아요
        print(title)
        part(t)
