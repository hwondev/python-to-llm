from word_count import word_count

def test_sentence():
    text = "나는 오늘 파이썬을 배운다 나는 내일도 파이썬을 배운다"
    assert word_count(text) == {"나는": 2, "오늘": 1, "파이썬을": 2, "배운다": 2, "내일도": 1}

def test_empty():
    assert word_count("") == {}
