import math

import numpy as np

from beta import steps_to_bottom
from bowl2 import descend
from momentum import heavy_ball

for big in (20, 200):                            # 굽은 정도 2와 big → 조건수 big / 2
    M = np.diag([2.0, big])
    p0 = np.array([10.0, 1.0])
    gd = steps_to_bottom(descend(lambda p: M @ p, p0, 2 / (2 + big), 5000))
    k = big / 2
    lr = 4 / (math.sqrt(2) + math.sqrt(big)) ** 2            # 모멘텀에 알맞은 학습률과 beta (알려진 공식)
    beta = ((math.sqrt(k) - 1) / (math.sqrt(k) + 1)) ** 2
    hb = steps_to_bottom(heavy_ball(lambda p: M @ p, p0, lr, beta, 5000))
    print(f"조건수 {k:>3.0f}  경사 하강 {gd:>3}걸음  모멘텀(학습률 {lr:.4f} · beta {beta:.2f}) {hb:>2}걸음")
