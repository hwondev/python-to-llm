import numpy as np

from line import grad, loss, make_points
from sgd import sgd

x, y = make_points(1000)


def test_small_rate_settles_lower():             # 학습률을 줄이면 바닥 근처에서 덜 흔들려요
    assert loss(*sgd(x, y, 0.01, 10, 2000), x, y) < loss(*sgd(x, y, 0.1, 10, 2000), x, y)


def test_batch_400_noise_near_prediction():      # 흔들림 ≈ 1.665 ÷ √400
    rng = np.random.default_rng(2)
    est = [grad(0.0, 0.0, x[i], y[i])[0] for i in (rng.integers(0, 1000, 400) for _ in range(2000))]
    assert abs(np.std(est) - 1.665 / 20) < 0.01
