from fractions import Fraction

from bayes import positive, posterior, prior


def test_sums_to_one():
    assert sum(posterior(prior, positive).values()) == 1


def test_disease():
    assert posterior(prior, positive)["병"] == Fraction(1, 6)


def test_two_positives():
    assert posterior(posterior(prior, positive), positive)["병"] == Fraction(99, 124)
