import sys

import numpy as np

from grid import draw
from ksvm import poly
from ring import R, Ry

Q = np.array([[1, 1], [2, 1.5], [1.5, 2.5], [-1, -1], [-2, -1.5], [-1.5, -2.5],   # +1
              [-1, 1], [-2, 1.5], [-1.5, 2.5], [1, -1], [2, -1.5], [1.5, -2.5]])  # −1
Qy = np.array([1] * 6 + [-1] * 6)               # 엇갈린 네 무리: 같은 부호 칸 +1

if __name__ == "__main__":
    name = sys.argv[1] if len(sys.argv) > 1 else "ring"
    X, y = (R, Ry) if name == "ring" else (Q, Qy)
    a, s = draw(poly, X, y)                      # 2차 커널 (x·z + 1)²
    print(f"{name} · 2차 커널 · 서포트 벡터 {np.sum(a > 1e-9)}개")
