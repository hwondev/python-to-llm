from curve import steep
from gd import descend, slope


def test_half_lands_in_one_step():               # 학습률 0.5 × 굽은 정도 2 = 1 → 한 걸음에 바닥
    assert descend(slope, 0.0, 0.5, 1)[-1] == 3.0


def test_past_limit_runs_away():                 # 학습률 × 굽은 정도가 2를 넘으면 바닥에서 멀어져요
    path = descend(steep(5), 0.0, 0.3, 10)
    assert abs(path[-1] - 3) > abs(path[0] - 3)
