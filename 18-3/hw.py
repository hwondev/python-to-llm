import math

import numpy as np

from dice import rng
from skew import faces, mu, p

sigma = math.sqrt(np.dot((faces - mu) ** 2, p))   # 찌그러진 주사위 한 번의 표준편차


def share(n, reps=100_000):                      # n개 평균이 ± 1 · 2 표준오차 안에 드는 비율
    m = rng.choice(faces, size=(reps, n), p=p).mean(axis=1)
    z = np.abs(m - mu) / (sigma / math.sqrt(n))
    return np.mean(z <= 1), np.mean(z <= 2)


if __name__ == "__main__":
    print(f"σ = {sigma:.4f}")
    for n in (30, 2):
        a, b = share(n)
        print(f"{n:>2}개 평균  ± 1 표준오차 안 {a:.1%}  ± 2 표준오차 안 {b:.1%}")
