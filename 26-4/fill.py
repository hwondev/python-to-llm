import numpy as np

from table import group, read_csv


def fill_mean(col):                              # 빈칸을 전체 평균으로
    return np.where(np.isnan(col), np.nanmean(col), col)


def fill_by(t, key, col):                        # 빈칸을 같은 key 값의 평균으로
    known = group(t[~np.isnan(t[col])], key, col)
    return np.array([known[k] if np.isnan(v) else v
                     for k, v in zip(t[key], t[col])])


if __name__ == "__main__":
    t = read_csv("cafe.csv")
    blank = np.isnan(t["temp"])
    print(f"빈칸 빼기  {len(t)}줄 → {len(t[~blank])}줄")
    by_mean, by_day = fill_mean(t["temp"]), fill_by(t, "day", "temp")
    for i in np.where(blank)[0]:
        print(f"{t['day'][i]:>3g}일 {t['menu'][i]:>9}  전체 평균 {by_mean[i]:.1f}"
              f"  같은 날 {by_day[i]:.1f}")
