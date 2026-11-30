# 07-1 · 06-3 과제 답 — count_char 테스트
from bigram import names
from count_char import count_char


def test_seo():
    assert count_char(names, "서") == 10


def test_jun():
    assert count_char(names, "준") == 7
