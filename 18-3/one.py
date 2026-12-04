import numpy as np

from ci import ci
from dice import roll

x = roll(30)                                     # 주사위 30번 — 진짜 평균은 모른다고 쳐요

if __name__ == "__main__":
    lo, hi = ci(x)
    print(f"평균 {np.mean(x):.3f}  표준편차 {np.std(x, ddof=1):.3f}")
    print(f"신뢰구간 [{lo:.2f}, {hi:.2f}]  3.5를 잡았나? {lo <= 3.5 <= hi}")
