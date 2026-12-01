import pytest
from vector import Vector
from matrix import Matrix

M = Matrix([[1, 2], [3, 4]])

def test_matvec():
    assert M @ Vector([1, 2]) == Vector([5, 11])

def test_matmat():
    assert M.transpose() == Matrix([[1, 3], [2, 4]])
    assert M @ M == Matrix([[7, 10], [15, 22]])

def test_shape():
    with pytest.raises(ValueError):
        Matrix([[1, 2], [3]])
