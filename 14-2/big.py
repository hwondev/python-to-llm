import time

import numpy as np
from hw import power

M = np.random.default_rng(0).random((2000, 2000))
A = M + M.T                                      # 2000 × 2000 · 칸 사백만 개
t = time.perf_counter()
lam, _ = power(A, steps=50)
t_power = time.perf_counter() - t
t = time.perf_counter()
top = np.linalg.eigvalsh(A)[-1]                  # 고유값 2000개를 모두 구해요
t_eigh = time.perf_counter() - t
print(f"power    {lam:.6f}   {t_power:.3f}초")
print(f"eigvalsh {top:.6f}   {t_eigh:.3f}초")
