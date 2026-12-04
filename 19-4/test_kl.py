import math

from cross import cross_entropy
from entropy import entropy
from kl import kl


def test_gap():                                  # KL = 교차 엔트로피 − 엔트로피 · 같으면 0
    p, q = [0.7, 0.3], [0.5, 0.5]
    assert math.isclose(kl(p, q), cross_entropy(p, q) - entropy(p))
    assert kl(p, p) == 0


def test_not_symmetric():                        # 방향을 바꾸면 값이 달라요
    assert kl([0.7, 0.3], [0.5, 0.5]) != kl([0.5, 0.5], [0.7, 0.3])
