from matrix import Matrix, identity

M = Matrix([[1, 2], [3, 4]])

def test_identity():
    assert identity(2) @ M == M

def test_identity_3():
    assert identity(3) == Matrix([[1, 0, 0], [0, 1, 0], [0, 0, 1]])
