from vec2 import Vector


def test_dot():
    assert Vector(1, 2).dot(Vector(3, 4)) == 11


def test_right_angle():
    assert Vector(1, 0).dot(Vector(0, 1)) == 0
