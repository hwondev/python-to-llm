import math

from diff import central
from first import even, loglike, mle
from grid import best
from nll import loss


def test_best_is_seven_tenths():                 # 앞면 7 / 10 → p = 0.7
    assert best == 0.7
    assert abs(central(loss, 0.7)) < 1e-6


def test_counts_win():                           # 센 비율이 고르게보다, 살짝 바꾼 것보다 그럴듯해요
    assert loglike(mle) > loglike(even)
    c, d = list(mle)[:2]
    moved = dict(mle, **{c: mle[c] + 0.01, d: mle[d] - 0.01})
    assert math.isclose(sum(moved.values()), 1) and loglike(mle) > loglike(moved)
