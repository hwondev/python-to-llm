import numpy as np

from line import grad, make_points
from sgd import sgd

x, y = make_points(1000)


def test_all_points_give_full_gradient():        # 모든 점을 넣으면 어림이 아니라 진짜 기울기
    idx = np.arange(1000)
    assert np.allclose(grad(0.0, 0.0, x[idx], y[idx]), grad(0.0, 0.0, x, y))


def test_small_batches_find_the_line():          # 묶음 10 · 100걸음이면 w ≈ 2, b ≈ 1
    w, b = sgd(x, y, 0.1, 10, 100)
    assert abs(w - 2) < 0.1 and abs(b - 1) < 0.1
