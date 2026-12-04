from fractions import Fraction

from naive import classify, like, labels, vocab


def test_like_sums_to_one():
    for c in labels:
        assert sum(like(w, c) for w in vocab) == 1


def test_free_coupon_is_spam():
    assert classify("무료 쿠폰")["스팸"] > Fraction(1, 2)


def test_unknown_words_keep_prior():
    assert classify("처음 보는 단어")["스팸"] == Fraction(1, 2)
