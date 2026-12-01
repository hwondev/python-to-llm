import math

from hw import taylor_sin


def test_eight_terms_at_3():
    assert abs(taylor_sin(3.0, 8) - math.sin(3.0)) < 1e-6
    assert abs(taylor_sin(3.0, 7) - math.sin(3.0)) > 1e-6


def test_three_terms_at_half():
    assert abs(taylor_sin(0.5, 3) - math.sin(0.5)) < 1e-4
