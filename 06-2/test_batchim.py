# 06-2 · 06-1 과제 답 — has_batchim 테스트 세 개
from batchim import has_batchim


def test_with_batchim():
    assert has_batchim("강")


def test_without_batchim():
    assert not has_batchim("가")


def test_not_hangul():
    assert not has_batchim("a")
