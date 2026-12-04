import numpy as np

from dice import rng

flips = rng.random(100_000) < 0.7                # 진짜 동전(앞면 0.7)을 100,000번

for q in (0.5, 0.7, 0.9):                        # 모델이 믿는 앞면 확률
    s = np.where(flips, np.log(1 / q), np.log(1 / (1 - q)))   # 던질 때마다 모델의 놀람
    print(f"모델 앞면 {q}  처음 10번 {s[:10].mean():.4f}  1,000번 {s[:1000].mean():.4f}  100,000번 {s.mean():.4f}")
