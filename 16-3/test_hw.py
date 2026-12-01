import numpy as np

from direction import slope_along
from grad import grad
from hw import f


def test_grad_matches_hand():
    assert np.allclose(grad(f, np.array([3.0, 4.0])), [6.0, 8.0], atol=1e-6)


def test_circle_direction_is_flat():
    side = np.array([-4.0, 3.0]) / 5
    assert abs(slope_along(f, np.array([3.0, 4.0]), side)) < 1e-6
