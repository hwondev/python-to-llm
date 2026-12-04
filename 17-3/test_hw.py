from fractions import Fraction

from hw import P


def test_given_sum8():
    assert P(lambda a, b: a == b and a + b == 8) / P(lambda a, b: a + b == 8) == Fraction(1, 5)


def test_even_independent():
    both = P(lambda a, b: a % 2 == 0 and (a + b) % 2 == 0)
    assert both == P(lambda a, b: a % 2 == 0) * P(lambda a, b: (a + b) % 2 == 0)
