import numpy as np

from table import read_csv

t = read_csv("cafe.csv")
w = t["weekday"]
weekend = (w == "sat") | (w == "sun")            # 둘 중 하나만 참이어도 참
ame = t["menu"] == "americano"

if __name__ == "__main__":
    for name, days in (("주말", weekend), ("평일", ~weekend)):
        rows = t[days & ame]
        print(f"① {name} 아메리카노 {rows['cups'].mean():.1f}잔  ({len(rows)}일)")
    print("② 기온 빈칸")
    t[np.isnan(t["temp"])].show(4)
