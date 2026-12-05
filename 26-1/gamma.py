import sys

import numpy as np

from grid import draw
from kernels import rbf
from ring import R, Ry

if __name__ == "__main__":
    g = float(sys.argv[1]) if len(sys.argv) > 1 else 0.5
    a, s = draw(lambda A, B: rbf(A, B, g), R, Ry)
    k, street = np.sum(a > 1e-9), np.sum(abs(s) < 1)
    print(f"g = {g} · 서포트 벡터 {k}개 · 길 안 칸 {street} / {s.size}")
