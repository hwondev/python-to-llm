from vector import Vector


def test_length():
    assert Vector(3, 4).length() == 5.0


def test_plus():
    u = Vector(3, 4).plus(Vector(1, 2))
    assert (u.x, u.y) == (4, 6)


def test_scaled():
    u = Vector(3, 4).scaled(2)
    assert (u.x, u.y) == (6, 8)
