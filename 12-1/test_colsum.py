import numpy as np
from colsum import matvec


def test_same_as_matmul():
    rng = np.random.default_rng(0)
    A = rng.integers(-9, 10, size=(4, 3))
    x = rng.integers(-9, 10, size=3)
    assert np.array_equal(matvec(A, x), A @ x)


def test_shape():
    A = np.ones((5, 2))
    assert matvec(A, np.array([1.0, 2.0])).shape == (5,)
