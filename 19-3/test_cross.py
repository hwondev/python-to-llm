import math

from cross import cross_entropy
from entropy import entropy


def test_floor():                                # 모델이 진짜와 같을 때 = 엔트로피, 다르면 더 커요
    true = [0.7, 0.3]
    assert math.isclose(cross_entropy(true, true), entropy(true))
    for q in (0.5, 0.6, 0.8, 0.9):
        assert cross_entropy(true, [q, 1 - q]) > entropy(true)


def test_zero():                                 # 일어나는 일에 확률 0 → 무한대
    assert cross_entropy([0.7, 0.3], [1.0, 0.0]) == math.inf
