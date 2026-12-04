from fractions import Fraction

from expect import E
from hw import gain_E, heads
from var import Var


def test_three_coins():
    assert E(heads) == Fraction(3, 2) and Var(heads) == Fraction(3, 4)


def test_fair_prize():
    assert gain_E({6: 6000}) == 0
