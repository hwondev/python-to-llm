import math

import numpy as np

from dice import roll

sigma = math.sqrt(35 / 12)                       # 주사위 한 번의 표준편차 (17-3)


def means(n, reps=1_000):                        # n번 던진 평균을 reps번 모아요
    return roll((reps, n)).mean(axis=1)


if __name__ == "__main__":
    for n in (10, 100, 1_000, 10_000):
        m = means(n)
        off = np.mean(np.abs(m - 3.5) >= 0.1)    # 0.1 넘게 빗나간 비율
        print(f"{n:>6,}번 평균  흔들림 {m.std():.4f}  σ/√n {sigma / math.sqrt(n):.4f}  0.1 넘게 빗나감 {off:.1%}")
