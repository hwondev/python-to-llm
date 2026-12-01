import numpy as np

from loss import ce_grad, cross_entropy


def test_loss_and_gradient():
    z = np.array([1.0, 2.0, 3.0])
    assert np.isclose(cross_entropy(z, 2), 0.4076, atol=1e-4)
    assert np.allclose(ce_grad(z, 2), [0.0900, 0.2447, -0.3348], atol=1e-4)


def test_shift_changes_nothing():
    z = np.array([1.0, 2.0, 3.0])
    assert np.isclose(cross_entropy(z + 5, 2), cross_entropy(z, 2))
    assert np.allclose(ce_grad(z + 5, 2), ce_grad(z, 2))
