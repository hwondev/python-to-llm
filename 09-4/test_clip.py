from vector import Vector
from layers import Clip

def test_clip():
    assert Clip(0, 5)(Vector([-3, 2, 9])) == Vector([0, 2, 5])

def test_clip_calls():
    c = Clip(0, 5)
    c(Vector([1]))
    assert c.calls == 1
