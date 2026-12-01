from diff import central
from hw import droot, root


def test_droot_matches_central():
    for x in (-2.0, 0.0, 1.0, 3.0):
        assert abs(droot(x) - central(root, x)) < 1e-8


def test_flat_at_zero():
    assert droot(0.0) == 0.0
