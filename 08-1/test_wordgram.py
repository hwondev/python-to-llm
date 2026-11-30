import random
from wordgram import nexts, make_sentence

def test_only_seen_pairs():
    random.seed(1)
    for _ in range(100):
        words = ["."] + make_sentence().split() + ["."]
        for a, b in zip(words, words[1:]):
            assert b in nexts[a]        # 문장에서 본 짝만 써요

def test_same_seed():
    random.seed(5)
    first = make_sentence()
    random.seed(5)
    assert make_sentence() == first

def test_max_words():
    random.seed(3)
    for _ in range(100):
        assert len(make_sentence(max_words=3).split()) <= 3
