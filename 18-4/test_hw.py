import math

from ci import ci
from hw import cover


def test_default_two():                          # k를 안 주면 18-3과 같아요
    assert ci([1, 2, 3, 4, 5]) == ci([1, 2, 3, 4, 5], 2)
    assert math.isclose(ci([1, 2, 3, 4, 5], 1)[0], 3 - math.sqrt(2) / 2)


def test_wider_catches_more():                   # 5번씩이면 k = 2.78이 더 잘 잡아요
    assert cover(5, 2.78, reps=2_000) > cover(5, 2, reps=2_000)
