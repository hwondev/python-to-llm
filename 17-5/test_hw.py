from fractions import Fraction

from bayes import positive, posterior


def test_rare_disease():
    p = posterior({"병": Fraction(1, 1000), "건강": Fraction(999, 1000)}, positive)
    assert p["병"] == Fraction(11, 566)


def test_bags():
    bag = posterior({"A": Fraction(1, 2), "B": Fraction(1, 2)}, {"A": Fraction(3, 4), "B": Fraction(1, 4)})
    assert bag["A"] == Fraction(3, 4)
