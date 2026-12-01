import math

from chain import dwave, wave
from diff import central
from layers import layers


def test_chain_rule_matches_central():
    for x in (0.3, 1.0, 1.7, 2.5):
        assert abs(dwave(x) - central(wave, x)) < 1e-6


def test_square_of_line():
    f = lambda x: (3 * x + 1)**2
    assert abs(central(f, 2.0) - 2 * (3 * 2.0 + 1) * 3) < 1e-6


def test_layers_product():
    x = 0.2
    a, b, c = layers(x)
    assert abs(2 * b * math.cos(a) * 3 - central(lambda t: layers(t)[2], x)) < 1e-6
