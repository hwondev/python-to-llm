from fractions import Fraction

from cond import given, ten
from hw import exact
from indep import independent


def test_given():
    assert given(lambda a, b: a == 6, ten) == Fraction(1, 2)
    assert given(lambda a, b: a == b, ten) == Fraction(1, 3)


def test_definition():
    A = lambda a, b: a == 6
    assert given(A, ten) == exact(lambda a, b: A(a, b) and ten(a, b)) / exact(ten)


def test_independent():
    left6 = lambda a, b: a == 6
    assert independent(left6, lambda a, b: a + b == 7)[2]
    assert not independent(left6, lambda a, b: a + b == 12)[2]
