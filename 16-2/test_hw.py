import numpy as np

from grad import grad
from hw import f


def test_grad_matches_hand():
    g = grad(f, np.array([1.0, 2.0, 3.0]))
    assert np.allclose(g, [5.0, 4.0, 3.0], atol=1e-6)


def test_step_goes_down():
    p = np.array([1.0, 2.0, 3.0])
    assert f(p - 0.1 * grad(f, p)) < f(p)
