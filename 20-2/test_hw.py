from curve import steep
from gd import descend, slope


def test_first_below_0001_is_36():               # 거리 × 0.8씩 → 36걸음에 처음 0.001 아래
    path = descend(slope, 0.0, 0.1, 40)
    assert 3 - path[35] >= 0.001 > 3 - path[36]


def test_limit_bounces_half_lands():             # 한계 그대로면 0 ↔ 6 · 절반이면 한 걸음에 바닥
    assert descend(steep(5), 0.0, 0.2, 2) == [0.0, 6.0, 0.0]
    assert descend(steep(5), 0.0, 0.1, 1)[-1] == 3.0
