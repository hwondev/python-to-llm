import math

import numpy as np

from direction import unit
from grad import bowl, grad

p = np.array([1.0, 1.0])
g = grad(bowl, p)
best = max(range(360), key=lambda d: g @ unit(d))  # 1° 간격으로 360방향을 다 재 봐요
print(f"가장 가파른 방향 {best}°   그때 기울기 {g @ unit(best):.4f}")
print(f"grad의 방향 {math.degrees(math.atan2(g[1], g[0])):.1f}°   grad의 길이 {np.linalg.norm(g):.4f}")
