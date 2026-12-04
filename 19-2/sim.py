import numpy as np

from dice import rng

flips = rng.random(100_000) < 0.7                # 앞면 확률 0.7인 동전 100,000번
s = np.where(flips, -np.log(0.7), -np.log(0.3))  # 던질 때마다의 놀람
run = np.cumsum(s) / np.arange(1, len(s) + 1)    # 놀람의 누적 평균

if __name__ == "__main__":
    for n in (10, 100, 1_000, 10_000, 100_000):
        print(f"{n:>7,}번  놀람의 평균 {run[n - 1]:.4f}")
    print(f"엔트로피        {-(0.7 * np.log(0.7) + 0.3 * np.log(0.3)):.4f}")
