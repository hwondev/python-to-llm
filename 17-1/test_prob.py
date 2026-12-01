from fractions import Fraction

import numpy as np

from dice import freq, roll
from events import big, even, exact
from two_dice import counts


def test_freq_sums_to_one():
    f = freq(roll(1000))
    assert np.isclose(f.sum(), 1.0) and np.all(f >= 0)


def test_addition_rule():
    both = exact(lambda s: even(s) & big(s))
    either = exact(lambda s: even(s) | big(s))
    assert either == exact(even) + exact(big) - both == Fraction(2, 3)


def test_two_dice():
    assert sum(counts.values()) == 36
    assert Fraction(counts[7], 36) == Fraction(1, 6)
