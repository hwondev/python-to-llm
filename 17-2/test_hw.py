from fractions import Fraction

from hw import exact, pairs


def test_pairs():
    assert len(pairs) == 36


def test_answers():
    assert exact(lambda a, b: a == b) == Fraction(1, 6)
    assert exact(lambda a, b: a + b >= 10) == Fraction(1, 6)
    assert 1 - exact(lambda a, b: a != 6 and b != 6) == Fraction(11, 36)
