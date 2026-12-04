import numpy as np

from beta import steps_to_bottom
from bowl2 import descend, grad
from momentum import heavy_ball

p0 = np.array([10.0, 1.0])


def test_beta_zero_is_plain_descent():           # beta 0이면 20-2의 경사 하강 그대로
    assert np.allclose(heavy_ball(grad, p0, 0.09, 0.0, 20), descend(grad, p0, 0.09, 20))


def test_momentum_reaches_bottom_faster():       # 같은 학습률에 beta 0.5면 걸음이 줄어요
    hb = steps_to_bottom(heavy_ball(grad, p0, 0.09, 0.5, 500))
    assert hb < steps_to_bottom(descend(grad, p0, 0.09, 500))
