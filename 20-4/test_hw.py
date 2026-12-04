import numpy as np

from beta import steps_to_bottom
from bowl2 import grad
from momentum import heavy_ball

p0 = np.array([10.0, 1.0])


def test_beta_04_beats_05():                     # 0.4가 0.5보다 빨라요
    fast = steps_to_bottom(heavy_ball(grad, p0, 0.09, 0.4, 3000))
    assert fast < steps_to_bottom(heavy_ball(grad, p0, 0.09, 0.5, 3000))


def test_momentum_keeps_011_in_bowl():           # 경사 하강은 튀던 0.11도 모멘텀이면 바닥으로
    assert np.linalg.norm(heavy_ball(grad, p0, 0.11, 0.5, 30)[-1]) < 0.001
