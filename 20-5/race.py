import math

import numpy as np

from adam import adam
from beta import steps_to_bottom
from bowl2 import descend
from momentum import heavy_ball

p0 = np.array([10.0, 1.0])
for big in (20, 200, 2000):                      # 조건수 10 · 100 · 1000
    g = lambda p: np.array([2.0, big]) * p       # 대각 그릇 diag(2, big)의 기울기
    k = big / 2
    gd = steps_to_bottom(descend(g, p0, 2 / (2 + big), 50000))
    lr = 4 / (math.sqrt(2) + math.sqrt(big)) ** 2
    beta = ((math.sqrt(k) - 1) / (math.sqrt(k) + 1)) ** 2
    hb = steps_to_bottom(heavy_ball(g, p0, lr, beta, 50000))
    ad = steps_to_bottom(adam(g, p0, 0.3, 50000))
    print(f"조건수 {k:>4.0f}  경사 하강 {gd:>4}걸음  모멘텀 {hb:>3}걸음  Adam {ad:>3}걸음")
