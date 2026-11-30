from flatten import flatten


def test_flatten():
    assert flatten([1, [2, 3], [4, [5, 6]]]) == [1, 2, 3, 4, 5, 6]


def test_empty():
    assert flatten([]) == []
