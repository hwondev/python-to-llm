from square import square


def test_square():
    M = square(3)
    assert M.shape == (3, 3)
    assert M.rows[1] == [3, 4, 5]
