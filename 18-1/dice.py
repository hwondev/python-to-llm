import numpy as np

rng = np.random.default_rng(0)                   # 시드 0 → 늘 같은 주사위


def roll(n):                                     # 주사위를 n번 던져요
    return rng.integers(1, 7, size=n)            # 1 이상 7 미만 → 1~6


def freq(rolls):                                 # 눈마다 나온 비율(상대도수)
    return np.array([np.mean(rolls == k) for k in range(1, 7)])


if __name__ == "__main__":
    for n in (60, 6_000, 600_000):
        f = freq(roll(n))
        print(f"{n:>7}번  {np.round(f, 3)}  1/6과 가장 먼 차이 {np.max(np.abs(f - 1 / 6)):.4f}")
