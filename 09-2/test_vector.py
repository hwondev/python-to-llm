import pytest
from vector import Vector


def test_ops():
    v, w = Vector([3, 4]), Vector([1, 2])
    assert v + w == Vector([4, 6])
    assert 2 * v == v * 2 == Vector([6, 8])
    assert v @ w == 11
    assert v.length() == 5.0


def test_size():
    with pytest.raises(ValueError):
        Vector([1, 2]) + Vector([1, 2, 3])
