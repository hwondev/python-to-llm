import sys

import numpy as np

from bars import bars
from dice import rng

faces = np.arange(1, 7)
p = [0.5, 0.2, 0.1, 0.1, 0.05, 0.05]             # 1이 잘 나오는 찌그러진 주사위
mu = float(np.dot(faces, p))                     # 기댓값 2.15

if __name__ == "__main__":
    n = int(sys.argv[1])
    m = rng.choice(faces, size=(10_000, n), p=p).mean(axis=1)
    print(f"찌그러진 주사위 {n}개 평균 · 10,000번 · 기댓값 {mu:.2f}")
    if n == 1:
        bars(m, 0.5, 6.5, 6)
    else:
        bars(m, 1.25, 3.05, 9)
