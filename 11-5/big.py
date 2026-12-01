import timeit
import numpy as np

n = 1000
F = np.random.default_rng(0).random((n, n))      # 천 줄 천 칸 · float64
G = F.astype(np.float32)                         # 같은 숫자 · float32
print(f"n = {n}   곱셈 {n ** 3:,}번")
for name, X in [("float64", F), ("float32", G)]:
    t = min(timeit.repeat(lambda: X @ X, number=10, repeat=5)) / 10
    print(f"{name:8} {t:.4f}초   1초에 {n ** 3 / t:,.0f}번쯤")
