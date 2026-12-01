import numpy as np

from hw import F
from jacobian import jacobian


def test_jacobian_matches_hand():
    J = jacobian(F, np.array([2.0, 3.0]))
    assert J.shape == (3, 2)
    assert np.allclose(J, [[3, 2], [1, 1], [4, 0]], atol=1e-6)


def test_linear_approximation():
    p, d = np.array([2.0, 3.0]), np.array([0.01, 0.01])
    assert np.allclose(F(p + d), F(p) + jacobian(F, p) @ d, atol=1e-3)
