import math

import numpy as np

from chain import both
from jacobian import jacobian, polar
from linear import A, layer, square


def test_polar_matches_hand():
    r, t = 2.0, math.pi / 6
    hand = [[math.cos(t), -r * math.sin(t)], [math.sin(t), r * math.cos(t)]]
    assert np.allclose(jacobian(polar, [r, t]), hand, atol=1e-6)


def test_layer_jacobian_is_A():
    assert np.allclose(jacobian(layer, [1.0, 2.0, 3.0]), A, atol=1e-6)


def test_chain_rule_is_a_product():
    p = np.array([2.0, math.pi / 6])
    product = jacobian(square, polar(p)) @ jacobian(polar, p)
    assert np.allclose(jacobian(both, p), product, atol=1e-5)
