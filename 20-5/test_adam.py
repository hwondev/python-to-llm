import numpy as np

from adam import adam
from beta import steps_to_bottom


def test_first_step_is_lr_in_every_direction():  # 기울기 크기와 상관없이 첫 걸음은 방향마다 학습률만큼
    path = adam(lambda p: np.array([2.0, 200.0]) * p, np.array([10.0, 10.0]), 0.3, 1)
    assert np.allclose(path[1], [9.7, 9.7])


def test_steps_do_not_grow_with_condition():     # 대각 그릇이면 조건수가 커져도 걸음 수가 같아요
    p0 = np.array([10.0, 1.0])
    easy = steps_to_bottom(adam(lambda p: np.array([2.0, 20.0]) * p, p0, 0.3, 5000))
    hard = steps_to_bottom(adam(lambda p: np.array([2.0, 2000.0]) * p, p0, 0.3, 5000))
    assert easy == hard
