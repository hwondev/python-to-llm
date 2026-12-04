import math

from hw import coin


def test_coin_spread():                          # 100번 비율의 흔들림 ≈ 0.5/10
    assert math.isclose(coin(100).std(), 0.05, rel_tol=0.1)


def test_how_many():
    assert round((0.5 / 0.01) ** 2) == 2_500
