import math

from ci import ci
from cover import cover


def test_small():                                # 1 ~ 5 → 평균 3 ± 2 × 0.7071
    lo, hi = ci([1, 2, 3, 4, 5])
    assert math.isclose(lo, 3 - math.sqrt(2)) and math.isclose(hi, 3 + math.sqrt(2))


def test_cover_thirty():                         # 30번씩이면 약 95%
    assert 0.93 < cover(30, reps=2_000) < 0.97
