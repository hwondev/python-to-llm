import numpy as np

from table import read_csv

if __name__ == "__main__":
    t = read_csv("cafe.csv")
    print(f"{len(t)}줄 · {len(t.cols)}열")
    t.show(5)
    temp, cups = t["temp"], t["cups"]
    print(f"한 메뉴 하루 평균 {cups.mean():.1f}잔")
    print(f"기온 평균 {temp.mean()} → 빈칸 {np.isnan(temp).sum()}개")
    print(f"빈칸 빼고 평균 {np.nanmean(temp):.1f}도")
    hot, cool = temp >= 25, temp < 20            # 참거짓 배열 두 개
    for name, rows in (("25도 이상", hot), ("20도 미만", cool)):
        tea = t[rows & (t["menu"] == "tea")]
        ame = t[rows & (t["menu"] == "americano")]
        print(f"{name}  차 {tea['cups'].mean():.1f}잔"
              f"  아메리카노 {ame['cups'].mean():.1f}잔  ({len(tea)}일)")
