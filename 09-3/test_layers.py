import pytest
from vector import Vector
from layers import Layer, Scale, Shift, ReLU, Chain

def test_each():
    v = Vector([1, -2, 3])
    assert Scale(2)(v) == Vector([2, -4, 6])
    assert Shift(Vector([1, 1, 1]))(v) == Vector([2, -1, 4])
    assert ReLU()(v) == Vector([1, 0, 3])

def test_chain():
    net = Chain([Scale(2), Shift(Vector([1, 1, 1])), ReLU()])
    assert net(Vector([1, -2, 3])) == Vector([3, 0, 7])
    assert net.calls == 1 and net.layers[2].calls == 1

def test_base():
    with pytest.raises(NotImplementedError):
        Layer()(Vector([1]))
