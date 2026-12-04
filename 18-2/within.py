import math

import numpy as np

from dice import roll

sigma = math.sqrt(35 / 12)
n = 30
se = sigma / math.sqrt(n)                        # 표준오차 (18-1)
m = roll((100_000, n)).mean(axis=1)
z = (m - 3.5) / se                               # 표준오차 몇 개만큼 떨어졌나

if __name__ == "__main__":
    print(f"주사위 {n}개 평균 · 100,000번 · 표준오차 {se:.4f}")
    for k in (1, 2, 3):
        print(f"3.5 ± {k} × 표준오차 안  {np.mean(np.abs(z) <= k):.1%}")
