import math

import numpy as np

from direction import slope_along, unit
from grad import grad


def f(p):                                        # 16-2 과제 — 둥근 그릇
    x, y = p
    return x**2 + y**2


if __name__ == "__main__":
    p = np.array([3.0, 4.0])
    g = grad(f, p)
    best = max(range(360), key=lambda d: g @ unit(d))
    print(f"grad {np.round(g, 6)}   손 계산 (2x, 2y) = (6, 8)")
    print(f"가장 가파른 방향 {best}°   그때 기울기 {g @ unit(best):.4f}")
    print(f"grad의 방향 {math.degrees(math.atan2(g[1], g[0])):.1f}°   grad의 길이 {np.linalg.norm(g):.4f}")
    side = np.array([-4.0, 3.0]) / 5
    print(f"(-4, 3) / 5 방향의 기울기 {slope_along(f, p, side):.6f}")
