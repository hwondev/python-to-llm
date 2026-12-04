from fractions import Fraction

from expect import E
from rv import die, total
from var import Var


def test_dist_sums_to_one():
    assert sum(die.values()) == 1 and sum(total.values()) == 1


def test_expectation():
    assert E(die) == Fraction(7, 2)
    assert E(total) == E(die) + E(die)
    assert E({2 * x + 1: p for x, p in die.items()}) == 2 * E(die) + 1


def test_variance():
    assert Var(die) == Fraction(35, 12)
    assert Var(total) == 2 * Var(die)
