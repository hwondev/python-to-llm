import numpy as np

from dice import roll

r = roll(1_000_000)                              # 주사위 백만 번
run = np.cumsum(r) / np.arange(1, len(r) + 1)    # 지금까지 던진 것의 평균

if __name__ == "__main__":
    for n in (10, 100, 1_000, 10_000, 100_000, 1_000_000):
        m = run[n - 1]
        print(f"{n:>9,}번  평균 {m:.4f}  3.5와 차이 {abs(m - 3.5):.4f}")
