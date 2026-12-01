from hw import nearest
from words import WORDS


def test_pairs():
    assert nearest("고양이") == "강아지"
    assert nearest("사과") == "수박"
    assert nearest("버스") == "자전거"


def test_same_with_all_directions():
    assert all(nearest(w) == nearest(w, k=5) for w in WORDS)
