import numpy as np
from fit import fit_line, fit_poly


def test_three_points():
    C, D = fit_line([1, 2, 3], [1, 2, 2])
    assert np.isclose(C, 2 / 3) and np.isclose(D, 1 / 2)


def test_error_is_perpendicular():
    t = np.array([1, 2, 3]); y = np.array([1, 2, 2])
    C, D = fit_line(t, y)
    e = y - (C + D * t)
    assert np.isclose(e.sum(), 0) and np.isclose(e @ t, 0)   # 두 열(1, t)과 직각


def test_matches_polyfit():
    rng = np.random.default_rng(1)
    t = rng.random(30) * 10
    y = rng.random(30)
    assert np.allclose(fit_line(t, y), np.polyfit(t, y, 1)[::-1])
    assert np.allclose(fit_poly(t, y, 2), np.polyfit(t, y, 2)[::-1])
