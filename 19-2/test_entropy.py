import math

from entropy import entropy


def test_coin():                                 # 공정한 동전 = log 2 · 한쪽만 나오면 0
    assert math.isclose(entropy([0.5, 0.5]), math.log(2))
    assert entropy([1.0, 0.0]) == 0


def test_even_is_largest():                      # 여섯 가지 중 고르게가 가장 커요
    assert entropy([1 / 6] * 6) > entropy([0.5, 0.2, 0.1, 0.1, 0.05, 0.05])
    assert math.isclose(entropy([1 / 6] * 6), math.log(6))
