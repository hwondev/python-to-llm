import numpy as np

from grad import grad
from hw import a, f, grad_f


def test_formula_matches_numeric():
    p = np.array([1.0, 1.0, 1.0])
    assert np.allclose(grad_f(p), [3, 0, 5])
    assert np.allclose(grad_f(p), grad(f, p), atol=1e-6)


def test_bottom():
    bottom = -a / 2
    assert np.isclose(f(bottom), -3.5)
    assert np.allclose(grad(f, bottom), 0, atol=1e-6)
