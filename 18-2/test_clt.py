import numpy as np

from bars import bars
from within import z


def test_bars_count_all():                       # 작은 예 — 칸마다 센 개수
    assert bars(np.array([1, 2, 2, 3, 3, 3]), 0.5, 3.5, 3).tolist() == [1, 2, 3]


def test_two_se():                               # 평균의 약 95%가 ± 2 표준오차 안
    assert 0.93 < np.mean(np.abs(z) <= 2) < 0.97
