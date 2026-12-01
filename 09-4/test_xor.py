from vector import Vector
from xor import net

def test_xor():
    for x, y in [([0, 0], 0), ([0, 1], 1), ([1, 0], 1), ([1, 1], 0)]:
        assert net(Vector(x)) == Vector([y])
