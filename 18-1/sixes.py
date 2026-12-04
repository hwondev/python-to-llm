import numpy as np

from dice import roll

r = roll(1_000_000)
six = np.cumsum(r == 6)                          # 지금까지 나온 6의 개수

if __name__ == "__main__":
    for n in (60, 600, 6_000, 60_000, 600_000):
        k = six[n - 1]
        print(f"{n:>7,}번  6이 {k:>7,}번  n/6과 개수 차이 {k - n / 6:>+7.0f}  비율 차이 {k / n - 1 / 6:+.4f}")
