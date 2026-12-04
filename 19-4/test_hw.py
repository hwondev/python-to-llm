from hw import bent, fair, half
from cross import cross_entropy
import zero


def test_not_same():                             # 두 방향의 교차 엔트로피는 달라요
    assert cross_entropy(fair, bent) != cross_entropy(bent, fair)


def test_half_is_worse():                        # 뒤 30개에서는 1씩이 0.5씩보다 덜 놀라요
    assert zero.avg_surprise(zero.plus1, zero.back) < zero.avg_surprise(half, zero.back)
