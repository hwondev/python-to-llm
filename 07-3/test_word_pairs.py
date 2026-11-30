from word_pairs import word_pairs

def test_sentence():
    pairs = word_pairs("나는 오늘 파이썬을 배운다 나는 내일도 파이썬을 배운다")
    assert pairs[("파이썬을", "배운다")] == 2
    assert len(pairs) == 6

def test_one_word():
    assert word_pairs("안녕") == {}
