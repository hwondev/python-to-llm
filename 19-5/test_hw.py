import math

from hw import ratios
from kl import kl


def test_kl_uniform():                           # KL(p ‖ 고르게 k) = log k − 엔트로피
    from entropy import entropy
    assert math.isclose(kl(ratios, [1 / 24] * 24), math.log(24) - entropy(ratios))


def test_positive():                             # 첫 글자는 고르지 않아요 → KL ＞ 0
    assert kl(ratios, [1 / 24] * 24) > 0
