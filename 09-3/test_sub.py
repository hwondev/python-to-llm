import pytest
from vector import Vector

def test_sub():
    assert Vector([5, 7]) - Vector([1, 2]) == Vector([4, 5])

def test_sub_size():
    with pytest.raises(ValueError):
        Vector([1, 2]) - Vector([1, 2, 3])
