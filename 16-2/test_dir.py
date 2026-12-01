import numpy as np

from direction import slope_along, unit
from grad import bowl, grad


def test_slope_is_grad_dot_u():
    p = np.array([1.0, 1.0])
    g = grad(bowl, p)
    for deg in (0, 30, 100, 250):
        assert abs(slope_along(bowl, p, unit(deg)) - g @ unit(deg)) < 1e-6


def test_steepest_is_grad_direction():
    p = np.array([2.0, -1.0])
    g = grad(bowl, p)
    u = g / np.linalg.norm(g)
    assert abs(slope_along(bowl, p, u) - np.linalg.norm(g)) < 1e-6


def test_contour_direction_is_flat():
    p = np.array([1.0, 1.0])
    g = grad(bowl, p)
    side = np.array([-g[1], g[0]]) / np.linalg.norm(g)  # grad를 90° 돌린 방향
    assert abs(slope_along(bowl, p, side)) < 1e-6
