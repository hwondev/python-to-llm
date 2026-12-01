import numpy as np

from gradcheck import gradcheck
from loss import ce_grad, cross_entropy
from softmax import softmax


def test_softmax_sums_to_one():
    p = softmax([3.0, -1.0, 0.5, 1000.0])
    assert np.isclose(p.sum(), 1.0) and np.all(p >= 0)


def test_ce_grad_passes_check():
    z = np.random.default_rng(1).normal(size=4)
    ok, err = gradcheck(lambda q: cross_entropy(q, 1), lambda q: ce_grad(q, 1), z)
    assert ok


def test_check_catches_bug():
    z = np.random.default_rng(1).normal(size=4)
    ok, err = gradcheck(lambda q: cross_entropy(q, 1), softmax, z)
    assert not ok
